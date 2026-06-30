# setup-retrieve.ps1
# Mind Loom — BM25 混合检索索引构建脚本
# 用法: powershell -ExecutionPolicy Bypass -File setup-retrieve.ps1
# 或:   .\setup-retrieve.ps1

param(
    [switch]$Force,          # 强制重建（即使索引已存在）
    [switch]$Incremental,    # 增量更新模式（仅处理新增/修改文件）
    [string]$WikiPath = "D:\Mind\Loom\wiki"
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RetrieveDir = Join-Path $WikiPath ".retrieve-bm25"

Write-Host "=== Mind Loom — BM25 Index Builder ===" -ForegroundColor Cyan
Write-Host "Wiki path: $WikiPath"
Write-Host "Index dir: $RetrieveDir"
Write-Host ""

# 检查 Python 可用性
$pythonCmd = $null
try {
    $pyVersion = & python --version 2>&1
    $pythonCmd = "python"
    Write-Host "[OK] Python found: $pyVersion" -ForegroundColor Green
} catch {
    try {
        $pyVersion = & python3 --version 2>&1
        $pythonCmd = "python3"
        Write-Host "[OK] Python3 found: $pyVersion" -ForegroundColor Green
    } catch {
        Write-Host "[ERROR] Python not found. Please install Python 3.8+ from https://www.python.org/" -ForegroundColor Red
        Write-Host "  After installation, run: pip install rank-bm25 jieba" -ForegroundColor Yellow
        exit 1
    }
}

# 检查依赖
Write-Host "Checking Python dependencies..."
$depsCheck = & $pythonCmd -c "import sys; missing = []; 
try: import jieba
except: missing.append('jieba');
try: import pickle
except: missing.append('pickle');
try: import json, hashlib, os, re
except: missing.append('stdlib');
if missing:
    print('MISSING:' + ','.join(missing))
    sys.exit(1)
else:
    print('OK')" 2>&1

if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Missing Python packages." -ForegroundColor Red
    Write-Host "  Run: pip install jieba rank-bm25" -ForegroundColor Yellow
    exit 1
}
Write-Host "[OK] Dependencies satisfied" -ForegroundColor Green

# 检查 rank_bm25 是否可用（它是纯 Python pip 包，不是 stdlib）
try {
    $null = & $pythonCmd -c "from rank_bm25 import BM25Okapi; print('OK')" 2>&1
} catch {
    Write-Host "[WARNING] rank-bm25 not found. Installing..." -ForegroundColor Yellow
    & $pythonCmd -m pip install rank-bm25 --quiet 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to install rank-bm25. Check your pip configuration." -ForegroundColor Red
        exit 1
    }
    Write-Host "[OK] rank-bm25 installed" -ForegroundColor Green
}

# 检查 numpy（rank_bm25 的依赖）
try {
    $null = & $pythonCmd -c "import numpy; print('OK')" 2>&1
} catch {
    Write-Host "[WARNING] numpy not found. Installing..." -ForegroundColor Yellow
    & $pythonCmd -m pip install numpy --quiet 2>&1
}

# 重建模式：如果索引目录存在且未强制，询问
if (Test-Path $RetrieveDir) {
    if (-not $Force -and -not $Incremental) {
        Write-Host "[INFO] Index directory already exists: $RetrieveDir" -ForegroundColor Yellow
        $existingManifest = Join-Path $RetrieveDir "manifest.json"
        if (Test-Path $existingManifest) {
            $manifest = Get-Content $existingManifest | ConvertFrom-Json
            Write-Host "  Existing index: $($manifest.total_files) files, built at $($manifest.built_at)"
        }
        Write-Host "  Use -Force to rebuild entirely, or -Incremental to update."
        exit 0
    }

    if ($Incremental) {
        Write-Host "[INFO] Incremental mode: scanning for changed files..."
    } else {
        Write-Host "[INFO] Force mode: removing old index..."
        Remove-Item -Recurse -Force $RetrieveDir
    }
}

# 创建索引目录
New-Item -ItemType Directory -Force -Path $RetrieveDir | Out-Null

# Python 内嵌脚本：构建 BM25 索引
$pythonScript = @"
import os, json, pickle, hashlib, re
from pathlib import Path
from datetime import datetime
from rank_bm25 import BM25Okapi
import jieba

WIKI_PATH = r'$WikiPath'
RETRIEVE_DIR = r'$RetrieveDir'
FORCE = $($Force.IsPresent.ToString().Lower())
INCREMENTAL = $($Incremental.IsPresent.ToString().Lower())

def tokenize(text):
    \"""
    混合中英文分词。
    - 中文：jieba 精确模式
    - 英文：空格分割 + 小写化 + 去短词（≤2字符）
    - Wikilinks：提取 [[...]] 中内容作为完整 token
    \"""
    tokens = []
    # 提取 wikilinks 中的页面名
    wikilinks = re.findall(r'\[\[([^\]]+)\]\]', text)
    for wl in wikilinks:
        # [[Note Name]] 和 [[Note Name|alias]] 两种格式
        name = wl.split('|')[0].strip()
        tokens.append(f'WIKI:{name.lower()}')
    # 移除 wikilinks 语法后对剩余文本分词
    clean_text = re.sub(r'\[\[[^\]]+\]\]', ' ', text)
    # 中文分词
    cn_tokens = list(jieba.cut(clean_text, cut_all=False))
    for t in cn_tokens:
        t = t.strip()
        if len(t) >= 2:
            tokens.append(t.lower())
    # 英文 token（单字保留，但去纯标点）
    en_tokens = re.findall(r'[a-zA-Z0-9]+', clean_text)
    for t in en_tokens:
        if len(t) >= 2:
            tokens.append(t.lower())
    return tokens

def file_hash(filepath):
    \"""计算文件 SHA256 用于增量检测。\"""
    h = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def collect_files(wiki_path):
    \"""收集所有 .md 文件，排除 .retrieve-bm25/ 和 meta/。\"""
    files = []
    exclude_dirs = {'.retrieve-bm25', 'meta', '.obsidian'}
    for root, dirs, filenames in os.walk(wiki_path):
        # 过滤排除目录
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        for f in filenames:
            if f.endswith('.md'):
                files.append(os.path.join(root, f))
    return sorted(files)

def build_index(files, retrieve_dir, incremental=False):
    \"""构建 BM25 索引并持久化。\"""
    manifest_path = os.path.join(retrieve_dir, 'manifest.json')
    index_path = os.path.join(retrieve_dir, 'index.pkl')
    
    old_manifest = {}
    if incremental and os.path.exists(manifest_path):
        with open(manifest_path, 'r', encoding='utf-8') as fm:
            old_manifest = json.load(fm)
    
    # 增量模式：检测变更文件
    if incremental and old_manifest:
        old_hashes = old_manifest.get('file_hashes', {})
        changed_files = []
        for fp in files:
            h = file_hash(fp)
            if fp not in old_hashes or old_hashes[fp] != h:
                changed_files.append(fp)
        if not changed_files:
            print(f'[INFO] No files changed since last build. Index is up to date.')
            return
        print(f'[INFO] Incremental: {len(changed_files)}/{len(files)} files changed. Rebuilding full index (BM25 requires full rebuild).')
    else:
        changed_files = files
    
    print(f'[INFO] Tokenizing {len(files)} files...')
    doc_texts = []
    doc_paths = []
    hashes = {}
    skipped = 0
    
    for i, fp in enumerate(files):
        try:
            with open(fp, 'r', encoding='utf-8') as fdoc:
                content = fdoc.read()
            tokens = tokenize(content)
            if len(tokens) < 5:
                skipped += 1
                continue
            doc_texts.append(tokens)
            doc_paths.append(fp)
            hashes[fp] = file_hash(fp)
        except Exception as e:
            print(f'  [WARN] Skipping {fp}: {e}')
            skipped += 1
        
        if (i + 1) % 10 == 0:
            print(f'  {i + 1}/{len(files)} files tokenized...')
    
    if not doc_texts:
        print('[ERROR] No valid documents found after tokenization.')
        return
    
    print(f'[INFO] Building BM25 index for {len(doc_texts)} documents (skipped {skipped} empty/short files)...')
    bm25 = BM25Okapi(doc_texts)
    
    print(f'[INFO] Saving index to {index_path}...')
    index_data = {
        'bm25': bm25,
        'doc_paths': doc_paths,
        'doc_count': len(doc_paths),
    }
    with open(index_path, 'wb') as f_idx:
        pickle.dump(index_data, f_idx)
    
    manifest = {
        'built_at': datetime.now().isoformat(),
        'total_files': len(doc_paths),
        'skipped_files': skipped,
        'wiki_path': WIKI_PATH,
        'index_path': index_path,
        'file_hashes': hashes,
        'version': '1.0.0'
    }
    with open(manifest_path, 'w', encoding='utf-8') as fm:
        json.dump(manifest, fm, indent=2, ensure_ascii=False)
    
    index_size_mb = os.path.getsize(index_path) / (1024 * 1024)
    print(f'[DONE] Index built: {len(doc_paths)} documents, {index_size_mb:.2f} MB')
    print(f'  Index: {index_path}')
    print(f'  Manifest: {manifest_path}')

# 主流程
print(f'Scanning wiki: {WIKI_PATH}')
files = collect_files(WIKI_PATH)
print(f'Found {len(files)} .md files')
build_index(files, RETRIEVE_DIR, incremental=INCREMENTAL)
"@

# 执行 Python 脚本
$pythonScriptPath = Join-Path $ScriptDir "_build_bm25_temp.py"
try {
    Set-Content -Path $pythonScriptPath -Value $pythonScript -Encoding UTF8
    & $pythonCmd $pythonScriptPath
    $exitCode = $LASTEXITCODE
} finally {
    Remove-Item -Force $pythonScriptPath -ErrorAction SilentlyContinue
}

if ($exitCode -ne 0) {
    Write-Host "[ERROR] Python script failed with exit code $exitCode" -ForegroundColor Red
    exit $exitCode
}

Write-Host ""
Write-Host "=== Setup complete ===" -ForegroundColor Cyan
Write-Host "Next steps:"
Write-Host "  1. Verify: /retrieve status"
Write-Host "  2. Test: /retrieve <your query>"
Write-Host "  3. Ingest auto-trigger: each /ingest will update BM25 incrementally"

---
id: note-20260503-ukbm
title: Latex学习笔记
type: note
tags:
- language
concepts: []
related: []
source: user
created_at: '20260503'
updated_at: '20260503'
confidence: 1.0
summary: ''
---

# LaTeX 学习笔记

## 一、概述与安装

LaTeX 是基于 TeX 的排版系统，专注于内容而非样式，广泛用于学术论文、书籍、简历和技术文档。

**发行版选择**：

| 系统 | 推荐发行版 |
|:---|:---|
| macOS | MacTeX |
| Windows | MiKTeX 或 TeX Live |
| Linux | TeX Live (`sudo apt install texlive-full`) |

**编辑器**：VS Code (LaTeX Workshop 插件)、TeXstudio、Overleaf(在线)。

**基本结构**：

```latex
\documentclass{article}          % 文档类型
\usepackage[utf8]{inputenc}     % 编码
\title{标题}
\author{作者}
\date{\today}

\begin{document}
\maketitle
% 正文内容
\end{document}
```

## 二、文档类型与页面设置

### 2.1 文档类 (documentclass)

| 类 | 用途 |
|:---|:---|
| `article` | 短篇文章、论文 |
| `report` | 较长报告，含章(chapter) |
| `book` | 书籍，双面排版 |
| `beamer` | 幻灯片 |
| `letter` | 信件 |

常用选项：`[12pt, a4paper, twocolumn]`

### 2.2 页面设置 (geometry 宏包)

```latex
\usepackage[a4paper, margin=1in]{geometry}
```

参数：`left`, `right`, `top`, `bottom`, `bindingoffset`

### 2.3 标题结构

```latex
\section{一级标题}
\subsection{二级标题}
\subsubsection{三级标题}
\paragraph{段落标题}
```

在 report/book 类中还有 `\chapter{章节标题}`。

## 三、文本格式

```latex
\textbf{粗体}           % 粗体
\textit{斜体}           % 斜体
\underline{下划线}      % 下划线
\texttt{等宽字体}       % 等宽/代码字体
\emph{强调}             % 强调（斜体或粗体取决于上下文）

{\large 大号}  {\small 小号}  {\tiny 极小}  {\huge 巨大}

\begin{center} 居中 \end{center}
\begin{flushright} 右对齐 \end{flushright}
```

### 列表

```latex
% 无序列表
\begin{itemize}
    \item 条目一
    \item 条目二
\end{itemize}

% 有序列表
\begin{enumerate}
    \item 第一步
    \item 第二步
\end{enumerate}

% 描述列表
\begin{description}
    \item[术语] 定义
\end{description}
```

## 四、数学公式

### 4.1 基本模式

| 模式 | 语法 | 效果 |
|:---|:---|:---|
| 行内公式 | `$x^2 + y^2 = 1$` | 内嵌于文本中 |
| 行间公式(无编号) | `\[ E = mc^2 \]` | 独立居中 |
| 行间公式(有编号) | `\begin{equation} ... \end{equation}` | 独立居中+编号 |
| 多行对齐 | `\begin{align} ... \end{align}` | 多行对齐+编号 |

### 4.2 常用符号

```latex
% 希腊字母
\alpha \beta \gamma \delta \epsilon \theta \lambda \mu \pi \sigma \phi \omega
\Gamma \Delta \Theta \Lambda \Pi \Sigma \Phi \Omega

% 上下标
x^{2}, x^{n+1}, x_{i}, x_{i,j}

% 分数
\frac{a}{b}, \frac{1}{1+\frac{1}{x}}

% 根号
\sqrt{x}, \sqrt[n]{x}

% 求和/积分/极限
\sum_{i=1}^{n} x_i, \prod_{i=1}^{n}, \int_{0}^{\infty} f(x)dx
\lim_{x \to 0} \frac{\sin x}{x} = 1

% 括号（自动适应大小）
\left( \frac{a}{b} \right), \left[ \right], \left\{ \right\}

% 矩阵
\begin{pmatrix} a & b \\ c & d \end{pmatrix}       % 圆括号
\begin{bmatrix} a & b \\ c & d \end{bmatrix}       % 方括号
\begin{vmatrix} a & b \\ c & d \end{vmatrix}       % 行列式

% 特殊函数
\sin, \cos, \tan, \log, \ln, \exp, \det, \max, \min

% 关系符
\leq, \geq, \neq, \approx, \equiv, \propto, \sim
\subset, \subseteq, \in, \notin, \forall, \exists, \emptyset, \infty
```

### 4.3 多行公式

```latex
% align 环境 - 各行独立编号
\begin{align}
    f(x) &= x^2 + 2x + 1 \\
    g(x) &= \int_0^x f(t) dt
\end{align}

% gather 环境 - 多公式居中
\begin{gather}
    E = mc^2 \\
    a^2 + b^2 = c^2
\end{gather}

% cases - 分段函数
f(x) = \begin{cases}
    0, & x < 0 \\
    x^2, & x \geq 0
\end{cases}
```

### 4.4 amsmath 宏包

几乎每个数学文档都需要 `\usepackage{amsmath}`。提供 `align*`, `gather*`, `cases`, `\text`, `\binom`, `\overset`, `\underset` 等。

## 五、表格

### 5.1 tabular 基础

```latex
\begin{tabular}{|c|l|r|p{3cm}|}
\hline
\textbf{居中} & \textbf{左对齐} & \textbf{右对齐} & \textbf{定宽} \\
\hline
行1列1 & 行1列2 & 行1列3 & 自动换行的长文本 \\
\hline
行2列1 & 行2列2 & 行2列3 & 内容 \\
\hline
\end{tabular}
```

列格式：`l`(左), `c`(居中), `r`(右), `p{width}`(定宽), `|`(竖线)

### 5.2 三线表 (booktabs)

```latex
\usepackage{booktabs}
\begin{tabular}{lcc}
\toprule
名称 & 值A & 值B \\
\midrule
项目1 & 10 & 20 \\
项目2 & 30 & 40 \\
\bottomrule
\end{tabular}
```

### 5.3 合并单元格

```latex
% 多列合并
\multicolumn{2}{|c|}{合并两列}

% 多行合并（需 multirow 宏包）
\usepackage{multirow}
\multirow{2}{*}{合并两行} & 列2 \\
                          & 列2第二行 \\
```

### 5.4 表格浮动

```latex
\begin{table}[htbp]
\centering
\begin{tabular}{...}
...
\end{tabular}
\caption{表格标题}
\label{tab:my-table}
\end{table}
```

`[htbp]` 含义：h(here), t(top), b(bottom), p(page)。LaTeX 会自行选择最优位置。

## 六、图片插入

```latex
\usepackage{graphicx}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.6\textwidth]{path/to/image.png}
\caption{图片标题}
\label{fig:my-figure}
\end{figure}
```

**常用选项**：

| 参数 | 示例 | 说明 |
|:---|:---|:---|
| `width` | `width=0.5\textwidth` | 宽度为页面文本宽度的 50% |
| `height` | `height=5cm` | 固定高度 |
| `scale` | `scale=0.8` | 缩放比例 |
| `angle` | `angle=90` | 旋转角度 |
| `trim` | `trim=1cm 2cm 1cm 2cm, clip` | 裁剪四边 |

### 子图 (subcaption 宏包)

```latex
\usepackage{subcaption}
\begin{figure}
\begin{subfigure}{0.48\textwidth}
    \includegraphics[width=\textwidth]{a.png}
    \caption{子图A}
\end{subfigure}
\begin{subfigure}{0.48\textwidth}
    \includegraphics[width=\textwidth]{b.png}
    \caption{子图B}
\end{subfigure}
\caption{总标题}
\end{figure}
```

## 七、参考文献

### 7.1 BibTeX 方式

```latex
% 1. 创建 references.bib 文件
@article{key2025,
  author  = {作者名},
  title   = {论文标题},
  journal = {期刊名},
  year    = {2025},
  volume  = {10},
  pages   = {1--20}
}

@book{lamport1994,
  author    = {Leslie Lamport},
  title     = {LaTeX: A Document Preparation System},
  year      = {1994},
  publisher = {Addison-Wesley}
}

% 2. 在 tex 文件中引用
\cite{key2025}
\cite{lamport1994}

% 3. 文档末尾
\bibliographystyle{plain}    % 或 unsrt, alpha, ieeetr
\bibliography{references}
```

### 7.2 biblatex 方式（推荐）

```latex
\usepackage[backend=biber, style=numeric]{biblatex}
\addbibresource{references.bib}
% 文档内用 \cite{}, \parencite{}, \textcite{}
% 末尾 \printbibliography
```

### 7.3 交叉引用

```latex
\label{sec:intro}    % 在章节中定义标签
\label{eq:einstein}  % 在公式中定义标签
\label{tab:data}     % 在表格中定义标签
\label{fig:pic}      % 在图片中定义标签

如第\ref{sec:intro}节所述，见公式\eqref{eq:einstein}。
```

## 八、常用宏包

| 宏包 | 用途 | 关键命令 |
|:---|:---|:---|
| `amsmath` | 数学增强 | align, cases, \text |
| `graphicx` | 图片插入 | \includegraphics |
| `geometry` | 页面设置 | 边距、纸张 |
| `hyperref` | 超链接、PDF 书签 | \href, \url, 自动跳转 |
| `booktabs` | 三线表 | \toprule, \midrule, \bottomrule |
| `xcolor` | 颜色支持 | \textcolor{red}{...} |
| `listings` | 代码排版 | 语法高亮、行号 |
| `minted` | 代码排版(Pygments) | 更美观的代码块 |
| `fontspec` | 系统字体 (XeLaTeX) | \setmainfont |
| `ctex` | 中文支持 | ctexart, ctexbook |
| `tikz` | 矢量绘图 | 流程图、示意图 |
| `pgfplots` | 数据绘图 | 折线图、柱状图 |
| `algorithm2e` | 伪代码 | 算法排版 |
| `fancyhdr` | 页眉页脚 | 自定义页眉页脚 |
| `tocloft` | 目录格式 | 自定义目录样式 |
| `enumitem` | 列表格式定制 | 调整缩进、标签样式 |

## 九、中文支持

```latex
% 使用 ctex 宏包（推荐）
\documentclass[UTF8]{ctexart}
\usepackage{ctex}

% 或用 XeLaTeX + fontspec
\usepackage{fontspec}
\setmainfont{Times New Roman}
\setCJKmainfont{SimSun}[AutoFakeBold]
```

编译时使用 XeLaTeX 或 LuaLaTeX 引擎。

## 十、交叉引用与目录

```latex
\tableofcontents           % 目录
\listoffigures             % 图目录
\listoftables              % 表目录

% 引用
\nameref{sec:label}        % 引用名称
\pageref{fig:label}        % 引用页码
\autoref{sec:label}        % 自动类型+编号 (hyperref)
```

## 十一、编译流程

```
.tex → (XeLaTeX/pdfLaTeX) → .pdf
     → (BibTeX/Biber)      → 参考文献处理
     → (MakeIndex)         → 索引处理
```

典型编译链：
```bash
xelatex main.tex
biber main          # 或 bibtex main
xelatex main.tex
xelatex main.tex    # 两次确保交叉引用正确
```

工具 `latexmk` 可自动处理多次编译：

```bash
latexmk -xelatex -pvc main.tex    # -pvc 监听文件变化
```

## 十二、常见模板结构

```
project/
├── main.tex              # 主文件
├── chapters/
│   ├── intro.tex
│   ├── method.tex
│   └── conclusion.tex
├── figures/
│   ├── result1.png
│   └── diagram.pdf
├── references.bib
└── style.sty              # 自定义样式（可选）
```

主文件引入章节：
```latex
\include{chapters/intro}
\include{chapters/method}
```

## 十三、排错速查

| 问题 | 原因 | 解决 |
|:---|:---|:---|
| `Undefined control sequence` | 未定义命令/未加载宏包 | 检查拼写，加载对应宏包 |
| `Missing $ inserted` | 数学环境外用数学符号 | 加 `$...$` |
| `Overfull hbox` | 文字超出行宽 | 断词或重写 |
| `File not found` | 图片/文件路径错误 | 检查路径和扩展名 |
| 图片不显示 | 未加载 graphicx 或格式不支持 | 使用 png/jpg/pdf 格式 |
| 交叉引用显示 ?? | 未编译两次 | 再编译一次 |
| 中文乱码 | 编译引擎或编码问题 | 用 XeLaTeX + UTF-8 |

---

> 参考：The Not So Short Introduction to LaTeX2e, LaTeX Wikibook, Overleaf Documentation

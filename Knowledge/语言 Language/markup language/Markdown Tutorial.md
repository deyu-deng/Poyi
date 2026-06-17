---
id: note-20260503-nzzs
title: Markdown Tutorial
type: note
tags:
- language
- ai
concepts: []
related: []
source: user
created_at: '20260503'
updated_at: '20260503'
confidence: 1.0
summary: 'Introduction of Markdown

  ---

  >Markdown is a lightweight markup language created by John Gruber in...'
---

Introduction of Markdown
---
>Markdown is a lightweight markup language created by John Gruber in 2004.
>It allows people to write documents using easy-to-write plain text format, which can be converted to HTML and manny other formats.

---
## 1. Basic Grammer
---
## 1.1 Heading
---
Markdown headings are indicated by '#,with 1-6 '#' signs corresponding to heading levels 1-6.
```markdown
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
##### Heading 5
###### Heading 6
```
**Rendered Output**
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
##### Heading 5
###### Heading 6
>⚠️**Note**： There must be a space between the `#`symbol and heading text.

---
### 1.2 Paragraphs and Line Breaks

**Paragraphs**:Separate paragraphs with blank lines.

```markdown
This is the first pragraph

This is the second paragragh
```
**Line Breaks**:

- Add two or more spaces at the end of a line ,then press Enter  

```markdown
This is the first line(with trailing spaces)  
This is the second line
```

- Or use the `<br>`tag:

```markdown
This is the first line<br>This is the second line
```
---
### 1.3 Text Formatting

| Syntax       | Description       | Example             |
| ------------ | ----------------- | ------------------- |
| `**text**`   | **Bold**          | `**bold**`          |
| `*text*`     | *Italic*          | `*italic*`          |
| `~~text~~`   | ~~Strikethrough~~ | `~~Strikethrough~~` |
| `` `code` `` | Inline code       | `` `code` ``        |
| `>text`      | Blockquote        | `>应用文本`             |

**Combined Usage:**


```markdown
***Bold and Italic***
__*Italic and Bold*__
~~***Combined***~~
```
---
## 2.Lists
### 2.1 Unordered Lists

Start with `-`,`*`,or `+`(it's recommended to use one consistently).
```markdown
- Item One
- Item Two
  - Sub-item One(indent with 2 spaces or 1 Tab) 
  - Sub-item Two
- Item Three        
```
**Rendered Output:**
- Item One
- Item Two
  - Sub-item One
  - Sub-item Two  
- Item Three

---

### 2.2 Ordered Lists

Start with a number follows by `.`.

```markdown
1. Frist item
2. Second item
3. Third item
```

**Rendered Output:**

1. First item
2. Second item
3. Third item

>**Tip**:The numerical order doesn't affect the rendered output, but it's recommended to write them in sequence

---

### 2.3 Task Lists(To-do List)

```markdown
- [x] Compeleted task
- [ ] Pending task
```
**Rendered Output**
- [x] Completed task
- [ ] Pending task

---

## 3. Code

### 3.1 Inline Code

Wrap text with `` ` ``.

```markdown
This is an example of inline code `console.log('Hello')`.
```

---

### 3.2 Code Blocks

Wrap with three backticks`` ``` ``,or use indentation (4 spaces or 1 Tab).

**Method 1:Backticks**
```markdown
```
This is text of code block
```js
function hello(){
	console.log("Hello, World!");
}
```

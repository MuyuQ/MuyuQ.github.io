# Markdown 语法和 MWeb 写作使用说明

## Markdown 的设计哲学

> Markdown 的目標是實現「易讀易寫」。
> 不過最需要強調的便是它的可讀性。一份使用 Markdown 格式撰寫的文件應該可以直接以純文字發佈，並且看起來不會像是由許多標籤或是格式指令所構成。
> Markdown 的語法有個主要的目的：用來作為一種網路內容的*寫作*用語言。

## 本文约定

如果有写 `效果如下：`，在 MWeb 编辑模式下需使用 `CMD + 4` 或 `CMD + R` 预览才能看到效果。

## 标题

Markdown 语法：

```
# 第一级标题 `<h1>` 
## 第二级标题 `<h2>` 
###### 第六级标题 `<h6>` 
```

在 MWeb 预览中，下面三行分别显示为一级、二级和六级标题。这里保留对应的标签，避免把示例混进文章目录。

<p id="h1"><strong>第一级标题</strong> <code>&lt;h1&gt;</code></p>
<p id="h2"><strong>第二级标题</strong> <code>&lt;h2&gt;</code></p>
<p id="h6"><small>第六级标题 <code>&lt;h6&gt;</code></small></p>

## 强调

Markdown 语法：

```
*这些文字会生成 `<em>`*
_这些文字在 MWeb 中会生成 `<u>`（下划线）_

**这些文字会生成`<strong>`**
__这些文字会生成`<strong>`__
```

在 MWeb 中的快捷键为：`CMD + U`、`CMD + I`、`CMD + B`

效果如下：

*这些文字会生成 `<em>`*
_这些文字在 MWeb 中会生成 `<u>`（下划线）_

**这些文字会生成`<strong>`**
__这些文字会生成`<strong>`__

## 换行

在行尾输入四个及以上空格后回车即可换行。
如果不想输入这么多空格、想让直接回车也能换行，请在设置中勾选：`Preferences` - `Themes` - `Translate newlines to <br> tags`

## 列表

### 无序列表

Markdown 语法：

```
* 项目一 无序列表 `* + 空格键`
* 项目二
    * 项目二的子项目一 无序列表 `TAB + * + 空格键`
    * 项目二的子项目二
```

在 MWeb 中的快捷键为：`Option + U`

效果如下：

* 项目一 无序列表 `* + 空格键`
* 项目二
    * 项目二的子项目一 无序列表 `TAB + * + 空格键`
    * 项目二的子项目二

### 有序列表

Markdown 语法：

```
1. 项目一 有序列表 `数字 + . + 空格键`
2. 项目二 
3. 项目三
    1. 项目三的子项目一 有序列表 `TAB + 数字 + . + 空格键`
    2. 项目三的子项目二
```

效果如下：

1. 项目一 有序列表 `数字 + . + 空格键`
2. 项目二 
3. 项目三
    1. 项目三的子项目一 有序列表 `TAB + 数字 + . + 空格键`
    2. 项目三的子项目二

### 任务列表（Task lists）

Markdown 语法：

```
- [ ] 任务一 未做任务 `- + 空格 + [ ]`
- [x] 任务二 已做任务 `- + 空格 + [x]`
```

效果如下：

- [ ] 任务一 未做任务 `- + 空格 + [ ]`
- [x] 任务二 已做任务 `- + 空格 + [x]`

## 图片

Markdown 语法：

```
![GitHub set up](http://zh.mweb.im/asset/img/set-up-git.gif)
格式: ![Alt Text](url)
```

`Control + Shift + I` 可插入 Markdown 语法。
如果是 MWeb 的文档库中的文档，还可以用拖放图片、`CMD + V` 粘贴、`CMD + Option + I` 导入这三种方式来添加图片。

在 MWeb 预览中，图片会显示在插入的位置。[查看示例原图](http://zh.mweb.im/asset/img/set-up-git.gif)

要把图片宽度设为 140，在图片描述后加上 `-w140`。这是 MWeb 的扩展语法，其他编辑器不一定支持。

`![GitHub set up-w140](http://zh.mweb.im/asset/img/set-up-git.gif)`

## 链接

Markdown 语法：

```
email <example@example.com>
[GitHub](http://github.com)
自动生成链接 <http://www.github.com/>
```

`Control + Shift + L` 可插入 Markdown 语法。
如果是 MWeb 的文档库中的文档，拖放或使用 `CMD + Option + I` 导入非图片文件时，会生成链接。

效果如下：

Email 链接：<example@example.com>
[链接标题 Github 网站](http://github.com)
自动生成链接像 <http://www.github.com/> 这样

## 区块引用

Markdown 语法：

```
某某说:
> 第一行引用
> 第二行引用文字
```

`CMD + Shift + B` 可插入 Markdown 语法。

效果如下：

某某说:
> 第一行引用
> 第二行引用文字

## 行内代码

Markdown 语法：

```
像这样即可：`<addr>` `code`
```

`CMD + K` 可插入 Markdown 语法。

效果如下：

像这样即可：`<addr>` `code`

## 多行代码块

Markdown 语法：

````
    ```js
    function fancyAlert(arg) {
        if(arg) {
            $.facebox({div:'#foo'})
        }
    }
    ```
````

`CMD + Shift + K` 可插入 Markdown 语法。

效果如下：

```js
function fancyAlert(arg) {
    if(arg) {
        $.facebox({div:'#foo'})
    }
}
```

## 时序图与流程图

Markdown 语法：

    ```sequence
    张三->李四: 嘿，小四儿, 写博客了没?
    Note right of 李四: 李四愣了一下，说：
    李四-->张三: 忙得吐血，哪有时间写。
    ```

    ```flow
    st=>start: 开始
    e=>end: 结束
    op=>operation: 我的操作
    cond=>condition: 确认？

    st->op->cond
    cond(yes)->e
    cond(no)->op
    ```

效果如下（需在 `Preferences` - `Themes` 中勾选 `Enable sequence & flow chart` 才会看到效果）：

```sequence
张三->李四: 嘿，小四儿, 写博客了没?
Note right of 李四: 李四愣了一下，说：
李四-->张三: 忙得吐血，哪有时间写。
```

```flow
st=>start: 开始
e=>end: 结束
op=>operation: 我的操作
cond=>condition: 确认？

st->op->cond
cond(yes)->e
cond(no)->op
```

更多请参考：<http://bramp.github.io/js-sequence-diagrams/>、<http://adrai.github.io/flowchart.js/>

## 表格

Markdown 语法：

```
第一格表头 | 第二格表头
--------- | -------------
内容单元格 第一列第一格 | 内容单元格第二列第一格
内容单元格 第一列第二格 多加文字 | 内容单元格第二列第二格
```

效果如下：

第一格表头 | 第二格表头
--------- | -------------
内容单元格 第一列第一格 | 内容单元格第二列第一格
内容单元格 第一列第二格 多加文字 | 内容单元格第二列第二格


## 删除线

Markdown 语法：

使用双波浪号包裹文字即可添加删除线：`~~删除这些~~`

效果如下：

~~删除这些~~

## 分隔线

以下三种写法均可生成分隔线：


```
***

*****

- - -
```

效果如下：

***

*****

- - -



## MathJax

Markdown 语法：

```
块级公式：
$$	x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a} $$

\\[ \frac{1}{\Bigl(\sqrt{\phi \sqrt{5}}-\phi\Bigr) e^{\frac25 \pi}} =
1+\frac{e^{-2\pi}} {1+\frac{e^{-4\pi}} {1+\frac{e^{-6\pi}}
{1+\frac{e^{-8\pi}} {1+\ldots} } } } \\]

行内公式： $\Gamma(n) = (n-1)!\quad\forall n\in\mathbb N$
```

效果如下（需在 `Preferences` - `Themes` 中勾选 `Enable MathJax` 才会看到效果）：

块级公式：
$$	x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a} $$

\\[ \frac{1}{\Bigl(\sqrt{\phi \sqrt{5}}-\phi\Bigr) e^{\frac25 \pi}} =
1+\frac{e^{-2\pi}} {1+\frac{e^{-4\pi}} {1+\frac{e^{-6\pi}}
{1+\frac{e^{-8\pi}} {1+\ldots} } } } \\]


行内公式： $\Gamma(n) = (n-1)!\quad\forall n\in\mathbb N$


## 脚注（Footnote）

Markdown 语法：

```
这是一个脚注：[^sample_footnote]
```

效果如下：

这是一个脚注：[^sample_footnote]

[^sample_footnote]: 这里是脚注信息


## 注释和阅读更多

```
<!-- comment -->
<!-- more -->
```

通过 `Actions -> Insert Read More Comment` 或快捷键 `Command + .` 插入。

**注意**：“阅读更多”功能仅用于生成网站或博客时，插入后需空一行。

## TOC

Markdown 语法：

```
[TOC]
```

效果如下：

[TOC]

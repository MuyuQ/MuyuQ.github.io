# Mcode

[打开博客](https://muyuq.github.io/) · [首页自测](docs/index.md) · [文章目录](docs/)

我的 Python、数据库和生活笔记。先猜一道题：**只改了副本，原列表里怎么也多了一个“水”？**

<p align="center">
  <a href=".github/images/mcode-quiz.webp"><img src=".github/images/mcode-quiz.webp" width="624" alt="桌面首页：展开 Python 浅拷贝题，查看输出和两个列表共享内层对象的原因"></a>
  <a href=".github/images/mcode-search.webp"><img src=".github/images/mcode-search.webp" width="204" alt="手机宽度下的深色搜索页：搜索 yield from，结果直接列出命中的小节"></a>
</p>

*本地预览：桌面端展开答案，模拟手机屏幕搜索小节。点击图片可放大。*

## 两位顾客，能查出几行？

甲下了两单，乙没下单。把顾客表放在左边，按顾客编号关联订单表。把 `INNER JOIN` 换成 `LEFT JOIN`，结果会多出谁？

<details>
<summary>展开对照两次查询</summary>

[![内连接只返回甲的两笔订单。左连接多出乙这一行，订单号为 NULL。](.github/images/join-rows.svg)](.github/images/join-rows.svg)

**多出乙这一行。** [左连接](docs/DB/MySQL多表查询.md)保留左表里没匹配上的顾客。想知道有几位顾客下过单？对内连接的结果[按顾客编号去重](<docs/DB/SELECT DISTINCT 语句.md>)，想想为什么不能连订单号一起选。

</details>

## 挑一篇读

- **Python**：[浅拷贝到底复制了什么？](<docs/Python/Python 拷贝机制详解：直接赋值、浅拷贝与深拷贝的原理与应用.md>) · [从 `yield` 到 `yield from`](<docs/Python/Python协程详解：从yield到yield from.md>)
- **Flask**：[一次请求经过哪些钩子？](docs/Python/Flask请求钩子指南.md)
- **代码之外**：[给琥珀选猫粮](docs/生活/琥珀的猫粮选定.md)

[写文章、本地预览与发布](doc/维护指南.md)

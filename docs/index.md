# Welcome to Mcode
一些分享，一些记录

## 从这里开始

第一次来，挑一个你正想弄明白的问题。想找某一篇，也可以直接搜关键词，例如 yield、DISTINCT 或「装饰器」。

- Python：[列表推导式](<Python/Python 列表推导式.md>)
- 数据库：[MySQL 基础语法](DB/MySQL基础语法.md)
- C 语言：[汉诺塔问题详解](C/汉诺塔问题详解.md)
- Mac：[macOS 使用小技巧](<Mac/Mac 的一些小技巧.md>)
- 写作：[Markdown 五分钟入门](杂/markdown.md)
- 生活：[琥珀的猫粮选定](生活/琥珀的猫粮选定.md)

## Python：复制过的列表，怎么还会一起变？

先猜一猜，下面两次修改，哪一次会影响原列表？

```python
a = [["茶"]]
b = a.copy()
b[0].append("水")
b.append(["咖啡"])
print(a)
```

<details>
<summary>看输出和原因</summary>
<p>输出是 <strong>[['茶', '水']]</strong>。浅拷贝只新建了外层列表，两个列表里的第一项还是同一个对象。第一处改的是共享的内层列表；第二处只往 <strong>b</strong> 的外层加了一项。</p>
</details>

先看[赋值、浅拷贝和深拷贝](<Python/Python 拷贝机制详解：直接赋值、浅拷贝与深拷贝的原理与应用.md>)的示意图。再读[函数参数](Python/Python函数参数详解：默认参数、可变参数与关键字参数.md)，想想为什么把空列表当作默认参数，有时会留下上一次调用的数据。

## MySQL：为什么查出来的行数不对？

有两位顾客，甲下了两单，乙没有下单。按顾客编号关联订单表，想让乙也出现在结果里，应该选哪种连接？

<details>
<summary>看连接方向和行数</summary>
<p>把顾客表放在左侧，使用 <strong>LEFT JOIN</strong>。甲匹配两单，占两行；乙没有匹配项，仍保留一行，订单列为 <strong>NULL</strong>。如果改成 <strong>INNER JOIN</strong>，就只剩甲的两行。</p>
</details>

先对照[多表查询](DB/MySQL多表查询.md)里的连接类型。如果只需要知道谁下过单，再看 [DISTINCT](<DB/SELECT DISTINCT 语句.md>)。试着解释：只选顾客编号和同时选出订单编号，去重后的行数为什么不同？

## Flask：一次请求经过哪些函数？

1. 看[端点与蓝图](Python/Flask端点与蓝图详解.md)，找出 URL 对应的视图。
2. 看[装饰器执行顺序](Python/Flask装饰器执行顺序.md)，区分注册函数和调用函数。
3. 对照[请求钩子](Python/Flask请求钩子指南.md)，标出视图执行前和响应返回前分别会发生什么。文中有旧版 Flask 示例，运行前先看版本注释。

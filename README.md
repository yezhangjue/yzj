# yzj

## Python 程序设计 实验六：程序控制结构

| 文件 | 任务说明 |
| --- | --- |
| 猜数游戏.py | 任务1：系统在指定范围内生成随机数，提示用户猜测并给出“太大了 / 太小了 / 猜对了”提示；猜对提前结束，次数用完则公布正确答案。 |
| 成绩统计.py | 任务2：输入 10 个成绩（输入 -1 提前结束），统计“优、良、中、及格、不及格”各等级人数。 |
| 水仙花数.py | 任务3：求 10000 以内的水仙花数（自幂数，各位数字的 n 次幂之和等于该数，n 为位数）。 |

### 运行方式

```bash
python 猜数游戏.py
python 成绩统计.py
python 水仙花数.py
```

## Python 程序设计 集合 / 字典 / 内置函数练习

| 文件 | 任务说明 |
| --- | --- |
| 集合并集.py | 任务(1)：输入包含若干集合的列表，用 reduce() 函数和 lambda 表达式求这些集合的并集。 |
| 等比数列求和.py | 任务(2)：输入首项、公比（不等于 1 且小于 36 的正整数）和自然数 n，输出等比数列前 n 项之和；关键步骤使用内置函数 int()。 |
| 出现次数最多字符.py | 任务(3)：输入一个字符串，用字典统计各字符出现次数，输出出现次数最多的字符及其次数。 |
| 字母数字频次统计.py | 任务(4)：输入任意长字符串，统计所有字母和数字的频次，结果以字典保存并输出。 |

### 运行方式

```bash
python 集合并集.py
python 等比数列求和.py
python 出现次数最多字符.py
python 字母数字频次统计.py
```

## Python 程序设计 字符串处理练习

| 文件 | 任务说明 |
| --- | --- |
| 字符统计.py | 任务(1)：输入字符串，统计长度、字母数、数字数、空格数及其他字符数。 |
| 回文判断.py | 任务(2)：判断输入字符串是否为回文，并输出判断结果。 |
| 子串查找替换分割连接.py | 任务(3)：对输入字符串进行指定子串的查找、替换，以及分割与连接。 |
| f-string学生信息表.py | 任务(4)：使用 f-string 格式化输出学生成绩信息表（简单报表）。 |
| 凯撒加密解密.py | 任务(5)：综合小程序，凯撒密码字符串加密 / 解密，字母按偏移量移动，数字与符号保持不变。 |

### 运行方式

```bash
python 字符统计.py
python 回文判断.py
python 子串查找替换分割连接.py
python f-string学生信息表.py
python 凯撒加密解密.py
```

## Python 函数基础练习

对应五项要求：基础函数定义、参数形式、递归函数、lambda 函数式处理、装饰器。代码位于 `python_practice/` 目录。

| 模块文件 | 对应要求 | 说明 |
| --- | --- | --- |
| `python_practice/basic_functions.py` | 1. 基础函数定义 | 最大值、素数判断、迭代阶乘、斐波那契数列 |
| `python_practice/parameters.py` | 2. 参数形式 | 默认参数、关键字参数、可变参数 `*args`、`**kwargs` |
| `python_practice/recursion.py` | 3. 递归函数 | 递归阶乘、汉诺塔问题 |
| `python_practice/functional.py` | 4. 函数式处理 | `lambda` 配合 `map()`、`filter()`、`reduce()` |
| `python_practice/decorator.py` | 5. 装饰器 | 日志装饰器（执行前后输出）、耗时统计装饰器 |

### 运行方式

```bash
cd python_practice
python main.py
```

也可以单独运行某个模块：

```bash
python basic_functions.py
python parameters.py
python recursion.py
python functional.py
python decorator.py
```

### 环境

- Python 3.8+
- `reduce` 需从 `functools` 导入

## Python 程序设计 面向对象（OOP）实验

| 文件 | 任务说明 |
| --- | --- |
| `oop_lab/task1_student.py` | 任务1：定义 Student 类（姓名、学号、成绩列表），实现成绩录入、平均分计算、等级评定，并创建对象测试。 |
| `oop_lab/task2_inheritance.py` | 任务2：父类 Person 与子类 Student、Teacher，演示继承（`super()` 复用初始化）与方法重写。 |
| `oop_lab/task3_polymorphism.py` | 任务3：Animal 父类与 Dog、Cat、Bird 子类，重写同名 `speak()` 方法，通过统一接口观察多态表现。 |
| `oop_lab/task4_special_methods.py` | 任务4：ScoreBook 类实现 `__str__()`、`__len__()` 与 `__add__()` 运算符重载（两个成绩簿合并）。 |
| `oop_lab/task5_grade_management.py` | 任务5：综合学生成绩管理系统，支持添加 / 删除 / 查找学生、录入成绩、排名统计与报表输出，含命令行交互菜单。 |

### 运行方式

```bash
cd oop_lab
python main.py
```

也可以单独运行某个任务模块：

```bash
python task1_student.py
python task2_inheritance.py
python task3_polymorphism.py
python task4_special_methods.py
python task5_grade_management.py
```

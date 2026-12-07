# Python 函数基础练习

本仓库覆盖 Python 函数与常用编程范式的基础练习，对应五项要求：

## 练习内容

| 模块文件 | 对应要求 | 说明 |
| --- | --- | --- |
| `python_practice/basic_functions.py` | 1. 基础函数定义 | 最大值、素数判断、迭代阶乘、斐波那契数列 |
| `python_practice/parameters.py` | 2. 参数形式 | 默认参数、关键字参数、可变参数 `*args`、`**kwargs` |
| `python_practice/recursion.py` | 3. 递归函数 | 递归阶乘、汉诺塔问题 |
| `python_practice/functional.py` | 4. 函数式处理 | `lambda` 配合 `map()`、`filter()`、`reduce()` |
| `python_practice/decorator.py` | 5. 装饰器 | 日志装饰器（执行前后输出）、耗时统计装饰器 |

## 运行方式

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

## 环境

- Python 3.8+
- `reduce` 需从 `functools` 导入

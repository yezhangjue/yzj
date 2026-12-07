# -*- coding: utf-8 -*-
"""
练习 2：参数形式
- 默认参数
- 关键字参数
- 可变参数 *args
- 关键字可变参数 **kwargs
"""


def greet(name, greeting="你好", punctuation="！"):
    """默认参数：greeting、punctuation 有默认值。"""
    return f"{greeting}，{name}{punctuation}"


def describe_person(name, age, city):
    """位置参数 + 关键字参数调用演示。"""
    return f"{name}，{age} 岁，来自 {city}"


def sum_all(*args):
    """*args：接收任意多个位置参数，打包成元组。"""
    return sum(args)


def make_profile(**kwargs):
    """**kwargs：接收任意多个关键字参数，打包成字典。"""
    return dict(kwargs)


def mixed(a, b=20, *args, **kwargs):
    """混合形式：必选位置参数 + 默认参数 + *args + **kwargs。"""
    return {
        "a": a,
        "b": b,
        "args": args,
        "kwargs": kwargs,
    }


def demo():
    # 默认参数：不传 greeting / punctuation 时使用默认值
    print(greet("小明"))
    print(greet("小红", greeting="早上好"))
    print(greet("老师", greeting="您好", punctuation="。"))

    # 关键字参数：按形参名传参，顺序可以打乱
    print(describe_person(city="赣州", age=20, name="小刚"))

    # *args：任意数量的位置参数
    print("sum_all() =", sum_all())
    print("sum_all(1, 2, 3, 4, 5) =", sum_all(1, 2, 3, 4, 5))

    # **kwargs：任意数量的关键字参数
    print(make_profile(name="小华", age=21, major="计算机", score=95))

    # 混合参数形式
    print(mixed(1, 2, 3, 4, 5, x=10, y=20))


if __name__ == "__main__":
    demo()

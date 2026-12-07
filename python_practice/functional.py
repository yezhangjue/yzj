# -*- coding: utf-8 -*-
"""
练习 4：lambda 配合 map()、filter()、reduce() 处理列表
"""

from functools import reduce


def demo():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # map()：对每个元素做平方
    squares = list(map(lambda x: x * x, numbers))
    print("map 平方：", squares)

    # filter()：筛选出偶数
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print("filter 偶数：", evens)

    # reduce()：累加求和
    total = reduce(lambda acc, x: acc + x, numbers, 0)
    print("reduce 累加和：", total)

    # reduce()：求列表中的最大值
    maximum = reduce(lambda a, b: a if a > b else b, numbers)
    print("reduce 最大值：", maximum)

    # 组合使用：先筛选偶数，再平方，再求和
    result = reduce(
        lambda acc, x: acc + x,
        map(lambda x: x * x, filter(lambda x: x % 2 == 0, numbers)),
        0,
    )
    print("偶数平方和：", result)


if __name__ == "__main__":
    demo()

# -*- coding: utf-8 -*-
"""
练习 1：基础函数定义
- 最大值函数
- 素数判断
- 阶乘（迭代实现）
- 斐波那契数列
"""


def my_max(a, b):
    """返回两个数中的较大值。"""
    return a if a > b else b


def max_of_list(numbers):
    """返回列表中的最大值（空列表返回 None）。"""
    if not numbers:
        return None
    result = numbers[0]
    for n in numbers[1:]:
        if n > result:
            result = n
    return result


def is_prime(n):
    """判断 n 是否为素数，是返回 True，否则返回 False。"""
    if not isinstance(n, int) or n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def factorial_iter(n):
    """阶乘：迭代实现。n! = 1 * 2 * ... * n。"""
    if n < 0:
        raise ValueError("阶乘只支持非负整数")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n):
    """返回斐波那契数列的前 n 项（从 0、1 开始）。"""
    if n <= 0:
        return []
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def demo():
    print("my_max(3, 9) =", my_max(3, 9))
    print("max_of_list([3, 7, 2, 9, 4]) =", max_of_list([3, 7, 2, 9, 4]))
    for x in [1, 2, 3, 17, 25, 97]:
        print(f"is_prime({x}) = {is_prime(x)}")
    print("factorial_iter(5) =", factorial_iter(5))
    print("fibonacci(10) =", fibonacci(10))


if __name__ == "__main__":
    demo()

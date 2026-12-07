# -*- coding: utf-8 -*-
"""
练习 5：简单装饰器
- 在被装饰函数执行前后输出日志
- 统计函数执行耗时
"""

import time
from functools import wraps


def log_decorator(func):
    """记录函数执行前后的输出。"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[装饰器] 即将调用函数：{func.__name__}")
        result = func(*args, **kwargs)
        print(f"[装饰器] 函数 {func.__name__} 执行完毕，返回值：{result}")
        return result

    return wrapper


def timing_decorator(func):
    """统计函数执行耗时（秒）。"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[耗时] {func.__name__} 执行用时：{elapsed:.6f} 秒")
        return result

    return wrapper


@log_decorator
def add(a, b):
    """被装饰的普通函数。"""
    return a + b


@timing_decorator
def slow_sum(n):
    """模拟一个稍慢的求和函数。"""
    total = 0
    for i in range(n):
        total += i
        time.sleep(0.01)
    return total


def demo():
    print("add(3, 5) =", add(3, 5))
    print("slow_sum(20) =", slow_sum(20))


if __name__ == "__main__":
    demo()

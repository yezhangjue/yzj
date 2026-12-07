# -*- coding: utf-8 -*-
"""
统一测试入口：依次运行各练习模块。
运行方式：python main.py
"""

import basic_functions
import parameters
import recursion
import functional
import decorator


def section(title):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)


if __name__ == "__main__":
    section("练习 1：最大值 / 素数 / 阶乘 / 斐波那契")
    basic_functions.demo()

    section("练习 2：默认参数 / 关键字参数 / *args / **kwargs")
    parameters.demo()

    section("练习 3：递归阶乘 / 汉诺塔")
    recursion.demo()

    section("练习 4：lambda + map / filter / reduce")
    functional.demo()

    section("练习 5：装饰器")
    decorator.demo()

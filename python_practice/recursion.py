# -*- coding: utf-8 -*-
"""
练习 3：递归函数
- 递归实现阶乘
- 汉诺塔问题（递归求解）
"""


def factorial_recursive(n):
    """递归阶乘：n! = n * (n-1)!，基线条件 0! = 1! = 1。"""
    if not isinstance(n, int) or n < 0:
        raise ValueError("阶乘只支持非负整数")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def hanoi(n, source="A", target="C", auxiliary="B"):
    """
    汉诺塔递归求解。
    将 n 个圆盘从 source 借助 auxiliary 移到 target，
    返回移动步骤列表，每条记录为 (from, to)。
    """
    steps = []

    def move(k, src, dst, aux):
        if k == 1:
            steps.append((src, dst))
            return
        move(k - 1, src, aux, dst)   # 上面 k-1 个圆盘：源 -> 辅助
        steps.append((src, dst))     # 最底下圆盘：源 -> 目标
        move(k - 1, aux, dst, src)   # k-1 个圆盘：辅助 -> 目标

    if n < 1:
        return steps
    move(n, source, target, auxiliary)
    return steps


def demo():
    for x in [0, 1, 5, 7]:
        print(f"factorial_recursive({x}) = {factorial_recursive(x)}")

    n = 3
    print(f"\n汉诺塔（{n} 个圆盘）移动步骤：")
    for i, (src, dst) in enumerate(hanoi(n), start=1):
        print(f"  第 {i} 步：{src} -> {dst}")


if __name__ == "__main__":
    demo()

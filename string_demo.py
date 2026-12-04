# -*- coding: utf-8 -*-
"""
字符串综合练习小程序
功能：
1. 统计字符串长度、字母数、数字数、空格数及其他字符数
2. 判断字符串是否为回文
3. 子串查找、替换、分割与连接
4. 使用 f-string 格式化输出学生信息表
5. 凯撒加密 / 解密 + 单词统计
"""


# -------------------- 任务 1：字符统计 --------------------
def count_chars(s: str) -> dict:
    """统计字符串中长度、字母、数字、空格及其他字符的数量。"""
    total = len(s)
    letters = sum(1 for ch in s if ch.isalpha())
    digits = sum(1 for ch in s if ch.isdigit())
    spaces = sum(1 for ch in s if ch.isspace())
    others = total - letters - digits - spaces
    return {
        "总长度": total,
        "字母数": letters,
        "数字数": digits,
        "空格数": spaces,
        "其他字符数": others,
    }


def task1():
    s = input("请输入要统计的字符串：")
    result = count_chars(s)
    print("\n===== 字符统计结果 =====")
    for key, value in result.items():
        print(f"{key}: {value}")


# -------------------- 任务 2：回文判断 --------------------
def is_palindrome(s: str, ignore_case: bool = True, ignore_non_alnum: bool = True) -> bool:
    """
    判断字符串是否为回文。
    ignore_case: 是否忽略大小写
    ignore_non_alnum: 是否忽略非字母数字字符（如标点、空格）
    """
    if ignore_non_alnum:
        s = "".join(ch for ch in s if ch.isalnum())
    if ignore_case:
        s = s.lower()
    return s == s[::-1]


def task2():
    s = input("请输入要判断的字符串：")
    strict = s == s[::-1]
    loose = is_palindrome(s)
    print("\n===== 回文判断结果 =====")
    print(f"严格比较（含大小写、空格、标点）: {'是回文' if strict else '不是回文'}")
    print(f"忽略大小写与非字母数字: {'是回文' if loose else '不是回文'}")


# -------------------- 任务 3：查找 / 替换 / 分割 / 连接 --------------------
def task3():
    s = input("请输入原始字符串：")

    # 子串查找
    sub = input("请输入要查找的子串：")
    index = s.find(sub)
    if index == -1:
        print(f"未找到子串 “{sub}”")
    else:
        print(f"子串 “{sub}” 首次出现的位置（下标）: {index}，共出现 {s.count(sub)} 次")

    # 子串替换
    old = input("请输入要被替换的子串：")
    new = input("请输入替换后的新子串：")
    replaced = s.replace(old, new)
    print(f"替换后的字符串: {replaced}")

    # 分割
    sep = input("请输入分隔符（直接回车则按空格分割）：")
    parts = s.split(sep if sep else None)
    print(f"分割结果（列表）: {parts}")

    # 连接
    joiner = input("请输入连接符（直接回车则用 “-” 连接）：")
    joined = (joiner if joiner else "-").join(parts)
    print(f"重新连接后的字符串: {joined}")


# -------------------- 任务 4：f-string 学生信息表 --------------------
def task4():
    students = [
        {"姓名": "张三", "学号": "20260101", "语文": 88, "数学": 95, "英语": 79},
        {"姓名": "李四", "学号": "20260102", "语文": 92, "数学": 86, "英语": 90},
        {"姓名": "王五", "学号": "20260103", "语文": 76, "数学": 81, "英语": 85},
    ]

    print("\n===== 学生成绩信息表 =====")
    # 表头：固定宽度对齐
    print(f"{'姓名':<6}{'学号':<12}{'语文':>6}{'数学':>6}{'英语':>6}{'总分':>8}{'平均分':>8}")
    print("-" * 56)
    for stu in students:
        total = stu["语文"] + stu["数学"] + stu["英语"]
        average = total / 3
        print(
            f"{stu['姓名']:<6}{stu['学号']:<12}"
            f"{stu['语文']:>6}{stu['数学']:>6}{stu['英语']:>6}"
            f"{total:>8}{average:>8.2f}"
        )


# -------------------- 任务 5：凯撒加密 / 解密 + 单词统计 --------------------
def caesar_cipher(text: str, shift: int, decrypt: bool = False) -> str:
    """凯撒密码：对字母按 shift 偏移，非字母字符保持不变。"""
    if decrypt:
        shift = -shift
    result = []
    for ch in text:
        if ch.islower():
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif ch.isupper():
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


def word_count(s: str) -> dict:
    """统计英文单词出现次数（忽略大小写，按非字母字符切分）。"""
    words = [w.lower() for w in "".join(ch if ch.isalpha() else " " for ch in s).split()]
    stats = {}
    for w in words:
        stats[w] = stats.get(w, 0) + 1
    return stats


def task5():
    print("\n----- 5.1 凯撒加密 / 解密 -----")
    text = input("请输入原文：")
    shift = int(input("请输入偏移量（整数）：") or "3")

    encrypted = caesar_cipher(text, shift)
    decrypted = caesar_cipher(encrypted, shift, decrypt=True)
    print(f"加密结果: {encrypted}")
    print(f"解密结果: {decrypted}")

    print("\n----- 5.2 单词统计 -----")
    sentence = input("请输入一段英文句子进行单词统计：")
    stats = word_count(sentence)
    if stats:
        print("单词出现次数：")
        for word, count in sorted(stats.items(), key=lambda x: -x[1]):
            print(f"  {word}: {count}")
        print(f"单词总数: {sum(stats.values())}")
    else:
        print("未识别到英文单词。")


# -------------------- 主菜单 --------------------
def main():
    menu = {
        "1": ("字符统计", task1),
        "2": ("回文判断", task2),
        "3": ("子串查找 / 替换 / 分割 / 连接", task3),
        "4": ("f-string 学生信息表", task4),
        "5": ("加密 / 解密与单词统计", task5),
    }
    while True:
        print("\n========== 字符串综合练习 ==========")
        for key, (name, _) in menu.items():
            print(f"  {key}. {name}")
        print("  0. 退出")
        choice = input("请选择功能编号：").strip()
        if choice == "0":
            print("再见！")
            break
        action = menu.get(choice)
        if action:
            action[1]()
        else:
            print("无效的选择，请重新输入。")


if __name__ == "__main__":
    main()

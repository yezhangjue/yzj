# 任务(1)：输入字符串，统计长度、字母数、数字数、空格数及其他字符数。


def main():
    s = input("请输入一个字符串：")

    letters = digits = spaces = others = 0
    for ch in s:
        if ch.isalpha():
            letters += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            others += 1

    print(f"字符串长度：{len(s)}")
    print(f"字母数：{letters}，数字数：{digits}，空格数：{spaces}，其他字符数：{others}")


if __name__ == "__main__":
    main()

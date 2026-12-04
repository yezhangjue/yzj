# 任务(3)：对输入字符串进行指定子串的查找、替换和分割连接。


def main():
    s = input("请输入字符串：")

    # 查找子串：首次出现位置与出现次数
    sub = input("请输入要查找的子串：")
    pos = s.find(sub)
    times = s.count(sub)
    if pos == -1:
        print(f"未找到子串 '{sub}'")
    else:
        print(f"子串 '{sub}' 首次出现位置：{pos}，共出现 {times} 次")

    # 替换子串
    new = input("请输入用于替换的子串：")
    print("替换后的字符串：", s.replace(sub, new))

    # 按指定分隔符分割，再用指定连接符重新连接
    sep = input("请输入分割符：")
    parts = s.split(sep)
    print("分割结果：", parts)

    connector = input("请输入连接符：")
    print("重新连接结果：", connector.join(parts))


if __name__ == "__main__":
    main()

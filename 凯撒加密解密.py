# 任务(5)：综合小程序 —— 凯撒密码加密 / 解密。
# 字母按偏移量前后移动，大小写分别保持；数字、空格和其他符号保持不变。


def shift(ch, key, encrypt=True):
    """把一个字母按 key 偏移，encrypt 为 True 加密（后移），否则解密（前移）。"""
    base = ord('A') if ch.isupper() else ord('a')
    offset = key if encrypt else -key
    return chr((ord(ch) - base + offset) % 26 + base)


def encrypt(text, key):
    return ''.join(shift(ch, key, True) if ch.isalpha() else ch for ch in text)


def decrypt(text, key):
    return ''.join(shift(ch, key, False) if ch.isalpha() else ch for ch in text)


def main():
    mode = input("请选择操作（1 加密 / 2 解密）：")
    text = input("请输入字符串：")
    key = int(input("请输入偏移量：")) % 26

    if mode == '1':
        print("加密结果：", encrypt(text, key))
    else:
        print("解密结果：", decrypt(text, key))


if __name__ == "__main__":
    main()

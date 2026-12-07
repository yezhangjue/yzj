# -*- coding: utf-8 -*-
"""
正则表达式综合实验（Python 标准库 re）
对应实验任务：
1. 验证手机号、邮箱、身份证号等常见格式            —— 01_待验证清单.csv
2. 从混合文本中提取数字、英文单词、日期            —— 02_混合文本.txt
3. re.sub() 完成敏感词替换与空白压缩              —— 03_违规留言.txt
4. 分组提取 URL、日期等结构化日志信息             —— 04_访问日志.txt
5. 统计文本中符合指定正则模式的字符串数量          —— 05_课程评论.txt
"""

import csv
import re
import os
from collections import Counter

# 数据文件所在目录（桌面）
DATA_DIR = r"C:\Users\筱陌\Desktop"

FILES = {
    "verify": os.path.join(DATA_DIR, "01_待验证清单.csv"),
    "mixed": os.path.join(DATA_DIR, "02_混合文本.txt"),
    "comment": os.path.join(DATA_DIR, "03_违规留言.txt"),
    "log": os.path.join(DATA_DIR, "04_访问日志.txt"),
    "review": os.path.join(DATA_DIR, "05_课程评论.txt"),
}


def read_text(path: str) -> str:
    """以 UTF-8 读取文本，失败时回退 GBK。"""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        with open(path, encoding="gbk") as f:
            return f.read()


# ==================== 任务 1：常见格式验证 ====================
# 手机号：1 开头，第二位 3-9，共 11 位半角数字（用 [0-9] 避免 \d 匹配全角数字）
RE_PHONE = re.compile(r"^1[3-9][0-9]{9}$")
# 邮箱：用户名不以点开头/结尾，域名单点分隔，后缀至少 2 位字母
RE_EMAIL = re.compile(
    r"^[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?"
    r"@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
)
# 身份证：6 位地区码 + 4 位年 + 2 位月 + 2 位日 + 3 位顺序码 + 1 位校验码(数字/X/x)
RE_IDCARD = re.compile(
    r"^[1-9][0-9]{5}"
    r"(?:19|20)[0-9]{2}"
    r"(?:0[1-9]|1[0-2])"
    r"(?:0[1-9]|[12][0-9]|3[01])"
    r"[0-9]{3}[0-9Xx]$"
)

VALIDATORS = {
    "手机号": RE_PHONE,
    "邮箱": RE_EMAIL,
    "身份证号": RE_IDCARD,
}


def task1_verify():
    print("\n" + "=" * 60)
    print("任务 1：手机号 / 邮箱 / 身份证号格式验证")
    print("=" * 60)
    passed = 0
    total = 0
    with open(FILES["verify"], encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row.get("取值"):
                continue
            kind = row["类型"].strip()
            value = row["取值"].strip()
            total += 1
            pattern = VALIDATORS.get(kind)
            ok = bool(pattern and pattern.match(value))
            passed += ok
            status = "通过" if ok else "不通过"
            print(f"[{status}] {kind:<5} {value}")
    print("-" * 60)
    print(f"合计：{passed}/{total} 条通过格式校验")


# ==================== 任务 2：提取数字 / 单词 / 日期 ====================
RE_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")          # 标准 yyyy-mm-dd 日期
RE_NUMBER = re.compile(r"[0-9]+(?:\.[0-9]+)?")       # 整数或小数
RE_WORD = re.compile(r"[A-Za-z]+")                   # 连续英文字母构成的单词


def task2_extract():
    print("\n" + "=" * 60)
    print("任务 2：从混合文本中提取日期、数字、英文单词")
    print("=" * 60)
    text = read_text(FILES["mixed"])

    dates = RE_DATE.findall(text)
    numbers = RE_NUMBER.findall(text)
    words = RE_WORD.findall(text)

    print(f"日期（{len(dates)} 个）：{dates}")
    print(f"数字（{len(numbers)} 个）：{numbers}")
    print(f"英文单词（{len(words)} 个）：{words}")
    # 单词去重统计示例
    print("去重后单词：", sorted(set(words)))


# ==================== 任务 3：敏感词替换 + 空白压缩 ====================
# 敏感词：广告引流、违规代写刷单等词类
RE_SENSITIVE = re.compile(
    r"广告|微信|免费|领取|视频|代考|代写|面议|QQ|兼职|刷单|"
    r"日结|链接|报名|真题|优惠券|论文|咨询|详聊"
)
# 连续空白：普通空白符 + 制表符 + 全角空格（\u3000）
RE_BLANK = re.compile(r"[\s\u3000]+")


def task3_clean():
    print("\n" + "=" * 60)
    print("任务 3：敏感词替换为 *** 并压缩连续空白")
    print("=" * 60)
    text = read_text(FILES["comment"])
    sensitive_hits = RE_SENSITIVE.findall(text)

    cleaned_lines = []
    for line in text.splitlines():
        # 先替换敏感词，再把连续空白（含全角空格）压缩为单个半角空格
        line = RE_SENSITIVE.sub("***", line)
        line = RE_BLANK.sub(" ", line).strip()
        cleaned_lines.append(line)
    cleaned = "\n".join(cleaned_lines)

    print("敏感词命中统计：", dict(Counter(sensitive_hits)))
    print("-" * 60)
    print("清洗后文本：")
    print(cleaned)


# ==================== 任务 4：日志分组提取结构化信息 ====================
# 每行：日期 时间 IP 方法 URL 状态码 耗时，使用命名分组
RE_LOG = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+"
    r"(?P<method>GET|POST|DELETE|PUT)\s+"
    r"(?P<url>\S+)\s+"
    r"(?P<status>\d{3})\s+"
    r"(?P<cost>\S+)$"
)
# 从 URL 中再分组提取协议、主机、路径
RE_URL = re.compile(
    r"^(?P<scheme>https?)://(?P<host>[^/\s]+)(?P<path>/[^\s]*)?"
)


def task4_parse_log():
    print("\n" + "=" * 60)
    print("任务 4：访问日志分组提取（日期/时间/IP/方法/URL/状态码/耗时）")
    print("=" * 60)
    text = read_text(FILES["log"])
    records = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = RE_LOG.match(line)
        if not m:
            print(f"[无法解析] {line}")
            continue
        rec = m.groupdict()
        u = RE_URL.match(rec["url"])
        if u:
            rec["scheme"] = u.group("scheme")
            rec["host"] = u.group("host")
            rec["path"] = u.group("path") or "/"
        else:
            rec["scheme"] = rec["host"] = rec["path"] = "-"
        records.append(rec)

    print(f"共解析 {len(records)} 条日志，前 5 条结构化结果：")
    for rec in records[:5]:
        print(
            f"{rec['date']} {rec['time']} | {rec['ip']:<15} | "
            f"{rec['method']:<6} | {rec['host']:<24} | {rec['path']:<32} | "
            f"状态 {rec['status']} | 耗时 {rec['cost']}s"
        )

    ip_counter = Counter(r["ip"] for r in records)
    status_counter = Counter(r["status"] for r in records)
    print("-" * 60)
    print("访问次数 Top3 IP：", ip_counter.most_common(3))
    print("状态码分布：", dict(status_counter))


# ==================== 任务 5：指定模式字符串数量统计 ====================
RE_TAG = re.compile(r"#[^#\s]+#")                 # 话题标签，如 #Python实验#
RE_EMAIL_FIND = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# 前后加数字边界 (?<![0-9]) / (?![0-9])，避免从身份证等长数字串中截出手机号
RE_PHONE_FIND = re.compile(r"(?<![0-9])1[3-9][0-9]{9}(?![0-9])")
RE_IDCARD_FIND = re.compile(
    r"(?<![0-9])[1-9][0-9]{5}(?:19|20)[0-9]{2}(?:0[1-9]|1[0-2])"
    r"(?:0[1-9]|[12][0-9]|3[01])[0-9]{3}[0-9Xx](?![0-9])"
)

PATTERNS = {
    "话题标签 #...#": RE_TAG,
    "邮箱": RE_EMAIL_FIND,
    "手机号": RE_PHONE_FIND,
    "身份证号": RE_IDCARD_FIND,
}


def task5_count():
    print("\n" + "=" * 60)
    print("任务 5：统计课程评论中各正则模式的命中数量")
    print("=" * 60)
    text = read_text(FILES["review"])
    for name, pattern in PATTERNS.items():
        hits = pattern.findall(text)
        print(f"{name:<14} 命中 {len(hits)} 个：{hits}")


def main():
    task1_verify()
    task2_extract()
    task3_clean()
    task4_parse_log()
    task5_count()
    print("\n全部任务执行完毕。")


if __name__ == "__main__":
    main()

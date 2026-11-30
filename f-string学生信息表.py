# 任务(4)：使用 f-string 格式化输出学生信息表（简单报表）。


def main():
    students = [
        ("张三", "2026001", 92, 88, 95),
        ("李四", "2026002", 78, 90, 85),
        ("王五", "2026003", 85, 76, 90),
    ]

    print("=" * 42)
    print(f"{'学生成绩表':^42}")
    print("=" * 42)
    print(f"{'姓名':<6}{'学号':<10}{'语文':>6}{'数学':>6}{'英语':>6}{'总分':>6}")
    print("-" * 42)

    for name, sid, chi, math, eng in students:
        total = chi + math + eng
        print(f"{name:<6}{sid:<10}{chi:>6}{math:>6}{eng:>6}{total:>6}")

    print("=" * 42)


if __name__ == "__main__":
    main()

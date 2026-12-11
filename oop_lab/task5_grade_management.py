"""任务5：综合小型面向对象程序——学生成绩管理系统。

功能：
- 添加 / 删除 / 按学号查找学生；
- 录入课程成绩；
- 统计平均分、等级，按平均分排名；
- 输出班级成绩报表；
- 提供命令行菜单与内置演示数据。
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class Student:
    """学生：姓名、学号与各门课程成绩。"""

    name: str
    student_id: str
    scores: Dict[str, float] = field(default_factory=dict)

    def add_score(self, course: str, score: float) -> None:
        if not 0 <= score <= 100:
            raise ValueError("成绩必须在 0~100 之间")
        self.scores[course] = float(score)

    def average(self) -> float:
        return sum(self.scores.values()) / len(self.scores) if self.scores else 0.0

    def rank_level(self) -> str:
        avg = self.average()
        if avg >= 90:
            return "优"
        if avg >= 80:
            return "良"
        if avg >= 70:
            return "中"
        if avg >= 60:
            return "及格"
        return "不及格"

    def __str__(self) -> str:
        score_text = "，".join(f"{c}:{v:.0f}" for c, v in self.scores.items()) or "无成绩"
        return (
            f"{self.student_id}  {self.name}  成绩[{score_text}]  "
            f"均分:{self.average():.2f}  {self.rank_level()}"
        )


class GradeManager:
    """成绩管理容器：维护学生集合，提供查询、统计与排名。"""

    def __init__(self):
        self._students: Dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        if student.student_id in self._students:
            raise ValueError(f"学号 {student.student_id} 已存在")
        self._students[student.student_id] = student

    def remove_student(self, student_id: str) -> bool:
        return self._students.pop(student_id, None) is not None

    def find(self, student_id: str) -> Optional[Student]:
        return self._students.get(student_id)

    def all_students(self) -> List[Student]:
        return list(self._students.values())

    def ranked(self) -> List[Student]:
        """按平均分从高到低排序。"""
        return sorted(self._students.values(), key=lambda s: s.average(), reverse=True)

    def class_average(self) -> float:
        students = self.all_students()
        return sum(s.average() for s in students) / len(students) if students else 0.0

    def report(self) -> str:
        lines = ["=" * 60, "学生成绩管理报表", "=" * 60]
        for i, student in enumerate(self.ranked(), start=1):
            lines.append(f"第{i}名  {student}")
        lines.append("-" * 60)
        lines.append(f"班级人数：{len(self._students)}，班级平均分：{self.class_average():.2f}")
        return "\n".join(lines)


def build_demo_manager() -> GradeManager:
    """生成一份内置演示数据，便于直接查看报表。"""
    manager = GradeManager()
    demo_data = [
        ("2024001", "张三", {"Python": 88, "高数": 76, "英语": 82}),
        ("2024002", "李四", {"Python": 95, "高数": 88, "英语": 90}),
        ("2024003", "王五", {"Python": 59, "高数": 63, "英语": 55}),
        ("2024004", "赵六", {"Python": 73, "高数": 81, "英语": 77}),
    ]
    for sid, name, scores in demo_data:
        student = Student(name=name, student_id=sid)
        for course, score in scores.items():
            student.add_score(course, score)
        manager.add_student(student)
    return manager


def interactive_menu() -> None:
    """命令行交互菜单。"""
    manager = build_demo_manager()
    menu = (
        "\n===== 学生成绩管理系统 =====\n"
        "1. 查看成绩报表（按平均分排名）\n"
        "2. 按学号查询学生\n"
        "3. 添加学生\n"
        "4. 录入成绩\n"
        "5. 删除学生\n"
        "0. 退出\n"
    )
    while True:
        print(menu)
        choice = input("请选择操作：").strip()
        try:
            if choice == "1":
                print(manager.report())
            elif choice == "2":
                sid = input("请输入学号：").strip()
                student = manager.find(sid)
                print(student if student else "未找到该学生。")
            elif choice == "3":
                sid = input("学号：").strip()
                name = input("姓名：").strip()
                manager.add_student(Student(name=name, student_id=sid))
                print("添加成功。")
            elif choice == "4":
                sid = input("学号：").strip()
                student = manager.find(sid)
                if not student:
                    print("未找到该学生。")
                    continue
                course = input("课程：").strip()
                score = float(input("成绩："))
                student.add_score(course, score)
                print("成绩录入成功。")
            elif choice == "5":
                sid = input("请输入要删除的学号：").strip()
                print("删除成功。" if manager.remove_student(sid) else "未找到该学生。")
            elif choice == "0":
                print("再见！")
                break
            else:
                print("无效选择，请重试。")
        except (ValueError, TypeError) as exc:
            print(f"操作失败：{exc}")


if __name__ == "__main__":
    interactive_menu()

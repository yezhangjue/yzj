"""任务1：定义 Student 类，包含属性和方法，并创建对象测试。

要点：
- ``__init__()`` 用于初始化实例属性；
- 类封装数据（姓名、学号、成绩列表）与操作（录入成绩、求平均分、评定等级）；
- 创建多个对象分别调用方法，观察实例之间互不影响。
"""


class Student:
    """学生类：封装姓名、学号与成绩，提供成绩录入、平均分、等级评定等方法。"""

    def __init__(self, name, student_id):
        # 实例属性
        self.name = name
        self.student_id = student_id
        self.scores = []  # 成绩列表

    def add_score(self, score):
        """录入一门课程成绩（0~100）。"""
        if not isinstance(score, (int, float)):
            raise TypeError("成绩必须是数字")
        if not 0 <= score <= 100:
            raise ValueError("成绩必须在 0~100 之间")
        self.scores.append(float(score))

    def average(self):
        """计算平均分；无成绩时返回 0。"""
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)

    def grade(self):
        """根据平均分返回五级等级。"""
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

    def __str__(self):
        return (
            f"Student(学号={self.student_id}, 姓名={self.name}, "
            f"成绩={self.scores}, 平均分={self.average():.2f})"
        )


def demo():
    """创建对象并测试类的各个方法。"""
    s1 = Student("张三", "2024001")
    s1.add_score(88)
    s1.add_score(92)
    s1.add_score(75)

    s2 = Student("李四", "2024002")
    s2.add_score(59)
    s2.add_score(63)

    for s in (s1, s2):
        print(s)
        print(f"  等级：{s.grade()}，课程门数：{len(s.scores)}")


if __name__ == "__main__":
    demo()

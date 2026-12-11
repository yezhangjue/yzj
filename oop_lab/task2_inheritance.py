"""任务2：定义父类与子类，演示继承和方法重写。

要点：
- 子类通过 ``super().__init__()`` 复用父类的初始化逻辑；
- 子类重写父类同名方法，在原有基础上扩展自身特征；
- 子类可以拥有父类没有的属性和方法。
"""


class Person:
    """父类：人类，封装姓名、年龄。"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        """父类方法：自我介绍。"""
        return f"大家好，我是{self.name}，今年{self.age}岁。"


class Student(Person):
    """子类：学生，继承 Person，并扩展学号、专业。"""

    def __init__(self, name, age, student_id, major):
        # 调用父类构造方法，复用父类初始化逻辑
        super().__init__(name, age)
        self.student_id = student_id
        self.major = major

    # 方法重写：在父类 introduce 基础上补充学生信息
    def introduce(self):
        return (
            f"大家好，我是{self.name}，今年{self.age}岁，"
            f"学号{self.student_id}，就读{self.major}专业。"
        )

    # 子类扩展方法
    def study(self, course):
        return f"{self.name}正在学习{course}。"


class Teacher(Person):
    """子类：教师，继承 Person，并扩展工号、教研室。"""

    def __init__(self, name, age, teacher_id, department):
        super().__init__(name, age)
        self.teacher_id = teacher_id
        self.department = department

    def introduce(self):
        return (
            f"大家好，我是{self.name}，今年{self.age}岁，"
            f"工号{self.teacher_id}，在{self.department}教研室工作。"
        )

    def teach(self, course):
        return f"{self.name}主讲{course}。"


def demo():
    person = Person("路人", 30)
    student = Student("王小明", 20, "20240101", "软件工程")
    teacher = Teacher("李教授", 45, "T10086", "计算机科学")

    print(person.introduce())
    print(student.introduce())
    print(student.study("面向对象程序设计"))
    print(teacher.introduce())
    print(teacher.teach("Python 程序设计"))


if __name__ == "__main__":
    demo()

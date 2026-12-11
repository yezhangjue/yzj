"""面向对象实验统一入口：依次演示任务 1~5。"""

import task1_student
import task2_inheritance
import task3_polymorphism
import task4_special_methods
import task5_grade_management


def main():
    print("\n########## 任务1：类与对象 ##########")
    task1_student.demo()

    print("\n########## 任务2：继承与方法重写 ##########")
    task2_inheritance.demo()

    print("\n########## 任务3：多态 ##########")
    task3_polymorphism.demo()

    print("\n########## 任务4：特殊方法与运算符重载 ##########")
    task4_special_methods.demo()

    print("\n########## 任务5：学生成绩管理系统（演示数据） ##########")
    manager = task5_grade_management.build_demo_manager()
    print(manager.report())


if __name__ == "__main__":
    main()

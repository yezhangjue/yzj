"""任务3：通过不同子类对象调用同名方法，观察多态表现。

要点：
- 父类定义统一接口 ``speak()``，各子类分别重写；
- 函数形参接收父类类型引用，运行时按实际对象类型分发到对应实现；
- 同一接口、不同行为，这就是多态。
"""


class Animal:
    """父类：动物。"""

    def __init__(self, name):
        self.name = name

    def speak(self):
        """同名接口：子类必须重写。"""
        raise NotImplementedError("子类必须重写 speak() 方法")


class Dog(Animal):
    def speak(self):
        return f"{self.name}（狗）：汪汪汪！"


class Cat(Animal):
    def speak(self):
        return f"{self.name}（猫）：喵喵喵！"


class Bird(Animal):
    def speak(self):
        return f"{self.name}（鸟）：叽叽喳喳！"


def make_speak(animal):
    """接收父类类型引用，调用同名方法——运行时按实际对象类型分发。"""
    print(animal.speak())


def demo():
    animals = [Dog("旺财"), Cat("咪咪"), Bird("小翠")]
    for animal in animals:
        make_speak(animal)  # 多态：同一接口，不同实现


if __name__ == "__main__":
    demo()

"""任务4：实现 ``__str__()``、``__len__()`` 与简单运算符重载。

要点：
- ``__str__()`` 定制 ``print`` / ``str()`` 时的对象展示形式；
- ``__len__()`` 使对象支持内置 ``len()``；
- ``__add__()`` 重载 ``+`` 运算符，实现两个成绩簿合并。
"""


class ScoreBook:
    """成绩簿：按课程保存成绩，演示特殊方法与运算符重载。"""

    def __init__(self, owner, scores=None):
        self.owner = owner
        self.scores = dict(scores or {})  # {课程: 成绩}

    def add(self, course, score):
        self.scores[course] = float(score)

    def average(self):
        if not self.scores:
            return 0.0
        return sum(self.scores.values()) / len(self.scores)

    def __len__(self):
        """返回课程门数，使对象支持 len()。"""
        return len(self.scores)

    def __str__(self):
        items = "，".join(f"{c}:{v:.0f}" for c, v in self.scores.items())
        return f"{self.owner}的成绩簿（{len(self)}门课，均分{self.average():.2f}）[{items}]"

    def __add__(self, other):
        """运算符重载：``+`` 合并两个成绩簿，同名课程取较高分。"""
        if not isinstance(other, ScoreBook):
            raise TypeError("只能与 ScoreBook 对象相加")
        merged = ScoreBook(f"{self.owner}+{other.owner}", dict(self.scores))
        for course, score in other.scores.items():
            if course not in merged.scores or score > merged.scores[course]:
                merged.scores[course] = score
        return merged


def demo():
    book1 = ScoreBook("张三")
    book1.add("Python", 88)
    book1.add("高数", 76)

    book2 = ScoreBook("张三")
    book2.add("Python", 91)
    book2.add("英语", 82)

    print(book1)
    print(book2)
    print(f"book1 课程门数：{len(book1)}")

    combined = book1 + book2  # 调用 __add__
    print(combined)
    print(f"合并后课程门数：{len(combined)}")


if __name__ == "__main__":
    demo()

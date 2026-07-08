
from problem1 import *

import unittest


class Thing:
    @class_method
    def foo(cls, x: int, y: int) -> tuple[str, int]:
        return (cls.__name__, x + y)


class Thing2(Thing):
    pass


class TestProblem1(unittest.TestCase):
    def test_example(self):
        self.assertEqual(Thing.foo(11, 7), ("Thing", 18))
        self.assertEqual(Thing().foo(11, 7), ("Thing", 18))
        self.assertEqual(Thing().foo(x=11, y=7), ("Thing", 18))
        self.assertEqual(Thing().foo(11, y=7), ("Thing", 18))

    def test_example2(self):
        self.assertEqual(Thing2.foo(11, 7), ("Thing2", 18))
        self.assertEqual(Thing2().foo(11, 7), ("Thing2", 18))
        self.assertEqual(Thing2().foo(x=11, y=7), ("Thing2", 18))
        self.assertEqual(Thing2().foo(11, y=7), ("Thing2", 18))


if __name__ == "__main__":
    unittest.main()
import unittest
from problem3 import LimitedString


class Thing:
    name = LimitedString(10)


class Person:
    name = LimitedString(10, can_delete=False)

    def __init__(self, name):
        self.name = name


class TestLimitedString(unittest.TestCase):
    def test_thing_valid_assignment_and_deletion(self):
        t = Thing()
        t.name = "Boo"
        self.assertEqual(t.name, "Boo")
        with self.assertRaises(ValueError):
            t.name = "Boo is perfect this afternoon"
        with self.assertRaises(ValueError):
            t.name = 13
        del t.name
        with self.assertRaises(AttributeError):
            _ = t.name

    def test_person_no_delete(self):
        p = Person("Boo")
        self.assertEqual(p.name, "Boo")
        with self.assertRaises(AttributeError):
            del p.name

    def test_has_str(self):
        p = Person("Boo")
        self.assertTrue(any([x == "Boo" for x in p.__dict__.values()]))


if __name__ == "__main__":
    unittest.main()
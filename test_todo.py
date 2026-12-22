import unittest
from todo import TodoList


class TestTodoList(unittest.TestCase):
    def test_add_todo(self):
        t = TodoList()
        t.add("复习汇编")
        self.assertEqual(len(t.list_all()), 1)
        self.assertEqual(t.list_all()[0]["title"], "复习汇编")

    def test_add_empty_raises(self):
        t = TodoList()
        with self.assertRaises(ValueError):
            t.add("   ")
    def test_complete_todo(self):
        t = TodoList()
        t.add("写实验报告")
        t.complete(0)
        self.assertTrue(t.list_all()[0]["done"])

    def test_complete_invalid_index(self):
        t = TodoList()
        with self.assertRaises(IndexError):
            t.complete(0)


if __name__ == "__main__":
    unittest.main()
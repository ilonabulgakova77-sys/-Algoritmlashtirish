"""Задача 5.5. Тип трикутника за трьома сторонами.

Запуск програми:  python 5.5.py
Запуск тестів:    python 5.5.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    a, b, c = map(float, input().split())
    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        print("не трикутник")
    elif a == b == c:
        print("рівносторонній")
    elif a == b or b == c or a == c:
        print("рівнобедрений")
    else:
        print("різносторонній")


class Test(unittest.TestCase):
    CASES = [
        ('3 4 5', 'різносторонній'),
        ('2 2 2', 'рівносторонній'),
        ('1 2 10', 'не трикутник'),
        ('5 5 8', 'рівнобедрений'),
        ('1 2 3', 'не трикутник'),
        ('2 2 4', 'не трикутник'),
        ('0 3 3', 'не трикутник'),
        ('-1 2 2', 'не трикутник'),
        ('8 5 5', 'рівнобедрений'),
    ]

    def test_cases(self):
        for text, expected in self.CASES:
            with self.subTest(input=text):
                buffer = io.StringIO()
                with patch("builtins.input", return_value=text), redirect_stdout(buffer):
                    main()
                self.assertEqual(buffer.getvalue().strip(), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        main()

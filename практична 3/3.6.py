"""Задача 3.6. Гіпотенуза, периметр і площа прямокутного трикутника.

Запуск програми:  python 3.6.py
Запуск тестів:    python 3.6.py test
"""
import io
import math
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    a, b = map(float, input().split())
    c = math.hypot(a, b)
    p = a + b + c
    s = a * b / 2
    print(f"c = {c:.2f}, P = {p:.2f}, S = {s:.2f}")


class Test(unittest.TestCase):
    CASES = [
        ('3 4', 'c = 5.00, P = 12.00, S = 6.00'),
        ('5 12', 'c = 13.00, P = 30.00, S = 30.00'),
        ('1 1', 'c = 1.41, P = 3.41, S = 0.50'),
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

"""Задача 3.1. Арифметичні дії над двома цілими числами.

Запуск програми:  python 3.1.py
Запуск тестів:    python 3.1.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    a, b = map(int, input().split())
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    print(f"{a} / {b} = {a / b:.2f}")
    print(f"{a} // {b} = {a // b}")
    print(f"{a} % {b} = {a % b}")


class Test(unittest.TestCase):
    CASES = [
        ('17 5', '17 + 5 = 22\n17 - 5 = 12\n17 * 5 = 85\n17 / 5 = 3.40\n17 // 5 = 3\n17 % 5 = 2'),
        ('-7 2', '-7 + 2 = -5\n-7 - 2 = -9\n-7 * 2 = -14\n-7 / 2 = -3.50\n-7 // 2 = -4\n-7 % 2 = 1'),
        ('0 5', '0 + 5 = 5\n0 - 5 = -5\n0 * 5 = 0\n0 / 5 = 0.00\n0 // 5 = 0\n0 % 5 = 0'),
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

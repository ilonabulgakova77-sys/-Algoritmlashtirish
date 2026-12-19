"""Задача 6.1. Сума й добуток цифр натурального числа.

Запуск програми:  python 6.1.py
Запуск тестів:    python 6.1.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    if n < 1:
        print("помилка")
    else:
        s = 0
        p = 1
        while n > 0:
            d = n % 10
            s += d
            p *= d
            n //= 10
        print(f"сума = {s}, добуток = {p}")


class Test(unittest.TestCase):
    CASES = [
        ('12345', 'сума = 15, добуток = 120'),
        ('7', 'сума = 7, добуток = 7'),
        ('10', 'сума = 1, добуток = 0'),
        ('999', 'сума = 27, добуток = 729'),
        ('100000', 'сума = 1, добуток = 0'),
        ('0', 'помилка'),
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

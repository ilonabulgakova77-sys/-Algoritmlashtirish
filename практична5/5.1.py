"""Задача 5.1. Найбільше з трьох чисел.

Запуск програми:  python 5.1.py
Запуск тестів:    python 5.1.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def fmt(x):
    """Ціле число виводить без дробової частини, дробове - з 2 знаками."""
    if x == int(x):
        return str(int(x))
    return f"{x:.2f}"


def main():
    a, b, c = map(float, input().split())
    if a >= b and a >= c:
        m = a
    elif b >= c:
        m = b
    else:
        m = c
    print(fmt(m))


class Test(unittest.TestCase):
    CASES = [
        ('5 9 2', '9'),
        ('7 7 7', '7'),
        ('-1 -5 -3', '-1'),
        ('2.5 2.5 1', '2.50'),
        ('0 0 0', '0'),
        ('3 9 9', '9'),
        ('9 3 9', '9'),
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

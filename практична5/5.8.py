"""Задача 5.8. Квадратне рівняння ax^2 + bx + c = 0.

Запуск програми:  python 5.8.py
Запуск тестів:    python 5.8.py test
"""
import io
import math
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
    if a == 0:
        if b == 0:
            if c == 0:
                print("безліч розв'язків")
            else:
                print("розв'язків немає")
        else:
            print(f"лінійне: x={fmt(-c / b)}")
    else:
        d = b * b - 4 * a * c
        if d > 0:
            x1 = (-b + math.sqrt(d)) / (2 * a)
            x2 = (-b - math.sqrt(d)) / (2 * a)
            print(f"x1={fmt(x1)}, x2={fmt(x2)}")
        elif d == 0:
            print(f"x={fmt(-b / (2 * a))}")
        else:
            print("коренів немає")


class Test(unittest.TestCase):
    CASES = [
        ('1 -3 2', 'x1=2, x2=1'),
        ('1 2 1', 'x=-1'),
        ('1 0 1', 'коренів немає'),
        ('0 2 4', 'лінійне: x=-2'),
        ('0 0 0', "безліч розв'язків"),
        ('0 0 5', "розв'язків немає"),
        ('1 0 0', 'x=0'),
        ('2 -4 2', 'x=1'),
        ('-1 0 4', 'x1=-2, x2=2'),
        ('1 1 -1', 'x1=0.62, x2=-1.62'),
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

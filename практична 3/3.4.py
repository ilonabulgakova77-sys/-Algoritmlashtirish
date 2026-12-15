"""Задача 3.4. Довжина кола і площа круга.

Запуск програми:  python 3.4.py
Запуск тестів:    python 3.4.py test
"""
import io
import math
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    r = float(input())
    c = 2 * math.pi * r
    s = math.pi * r ** 2
    print(f"C = {c:.2f}, S = {s:.2f}")


class Test(unittest.TestCase):
    CASES = [
        ('2.5', 'C = 15.71, S = 19.63'),
        ('1', 'C = 6.28, S = 3.14'),
        ('0', 'C = 0.00, S = 0.00'),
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

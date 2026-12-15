"""Задача 5.3. Високосний рік.

Запуск програми:  python 5.3.py
Запуск тестів:    python 5.3.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    year = int(input())
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print("так")
    else:
        print("ні")


class Test(unittest.TestCase):
    CASES = [
        ('2024', 'так'),
        ('1900', 'ні'),
        ('2000', 'так'),
        ('2023', 'ні'),
        ('4', 'так'),
        ('100', 'ні'),
        ('2100', 'ні'),
        ('1600', 'так'),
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

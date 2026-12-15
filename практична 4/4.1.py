"""Задача 4.1. Цифри чотирицифрового числа у зворотному порядку.

Запуск програми:  python 4.1.py
Запуск тестів:    python 4.1.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    a = n // 1000
    b = n // 100 % 10
    c = n // 10 % 10
    d = n % 10
    print(d * 1000 + c * 100 + b * 10 + a)


class Test(unittest.TestCase):
    CASES = [
        ('1234', '4321'),
        ('1000', '1'),
        ('9870', '789'),
        ('1111', '1111'),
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

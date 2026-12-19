"""Задача 6.4. Число навпаки (без рядків).

Запуск програми:  python 6.4.py
Запуск тестів:    python 6.4.py test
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
        rev = 0
        while n > 0:
            rev = rev * 10 + n % 10
            n //= 10
        print(rev)


class Test(unittest.TestCase):
    CASES = [
        ('12345', '54321'),
        ('1200', '21'),
        ('7', '7'),
        ('100', '1'),
        ('121', '121'),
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

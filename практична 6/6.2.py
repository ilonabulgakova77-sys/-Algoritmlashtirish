"""Задача 6.2. Кількість цифр і кількість парних цифр.

Запуск програми:  python 6.2.py
Запуск тестів:    python 6.2.py test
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
        count = 0
        even = 0
        while n > 0:
            d = n % 10
            count += 1
            if d % 2 == 0:
                even += 1
            n //= 10
        print(f"цифр = {count}, парних = {even}")


class Test(unittest.TestCase):
    CASES = [
        ('70524', 'цифр = 5, парних = 3'),
        ('1', 'цифр = 1, парних = 0'),
        ('2', 'цифр = 1, парних = 1'),
        ('1000', 'цифр = 4, парних = 3'),
        ('13579', 'цифр = 5, парних = 0'),
        ('24680', 'цифр = 5, парних = 5'),
        ('-5', 'помилка'),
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

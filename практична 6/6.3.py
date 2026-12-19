"""Задача 6.3. Найбільша та найменша цифри числа.

Запуск програми:  python 6.3.py
Запуск тестів:    python 6.3.py test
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
        mx = 0
        mn = 9
        while n > 0:
            d = n % 10
            if d > mx:
                mx = d
            if d < mn:
                mn = d
            n //= 10
        print(f"max = {mx}, min = {mn}")


class Test(unittest.TestCase):
    CASES = [
        ('58391', 'max = 9, min = 1'),
        ('7', 'max = 7, min = 7'),
        ('1000', 'max = 1, min = 0'),
        ('99999', 'max = 9, min = 9'),
        ('10', 'max = 1, min = 0'),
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

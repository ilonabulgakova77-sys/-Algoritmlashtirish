"""Задача 4.2. Сума та добуток цифр п'ятицифрового числа.

Запуск програми:  python 4.2.py
Запуск тестів:    python 4.2.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    a = n // 10000
    b = n // 1000 % 10
    c = n // 100 % 10
    d = n // 10 % 10
    e = n % 10
    print(f"сума = {a + b + c + d + e}, добуток = {a * b * c * d * e}")


class Test(unittest.TestCase):
    CASES = [
        ('12345', 'сума = 15, добуток = 120'),
        ('10000', 'сума = 1, добуток = 0'),
        ('99999', 'сума = 45, добуток = 59049'),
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

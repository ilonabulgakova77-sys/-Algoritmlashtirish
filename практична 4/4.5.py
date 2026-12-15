"""Задача 4.5. Дні у повні тижні й дні.

Запуск програми:  python 4.5.py
Запуск тестів:    python 4.5.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    days = int(input())
    weeks = days // 7
    rest = days % 7
    print(f"{weeks} тиж {rest} дн")


class Test(unittest.TestCase):
    CASES = [
        ('25', '3 тиж 4 дн'),
        ('0', '0 тиж 0 дн'),
        ('6', '0 тиж 6 дн'),
        ('7', '1 тиж 0 дн'),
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

"""Задача 4.10. Дата ДДММРР у вигляді ДД.ММ.20РР.

Запуск програми:  python 4.10.py
Запуск тестів:    python 4.10.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    dd = n // 10000
    mm = n // 100 % 100
    yy = n % 100
    print(f"{dd:02}.{mm:02}.20{yy:02}")


class Test(unittest.TestCase):
    CASES = [
        ('150326', '15.03.2026'),
        ('311224', '31.12.2024'),
        ('010199', '01.01.2099'),
        ('010100', '01.01.2000'),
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

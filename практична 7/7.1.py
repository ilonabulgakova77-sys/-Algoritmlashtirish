"""Задача 7.1. Довжина, перший і останній символи, рядок навпаки.

Запуск програми:  python 7.1.py
Запуск тестів:    python 7.1.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    s = input()
    if s == "":
        print("порожній рядок")
    else:
        q = '"'
        print(f"{len(s)}, '{s[0]}', '{s[-1]}', {q}{s[::-1]}{q}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['програма'], '8, \'п\', \'а\', "амаргорп"'),
        (['а'], '1, \'а\', \'а\', "а"'),
        (['Hello world'], '11, \'H\', \'d\', "dlrow olleH"'),
        ([' x '], '3, \' \', \' \', " x "'),
        ([''], 'порожній рядок'),
    ]

    def test_cases(self):
        for inputs, expected in self.CASES:
            with self.subTest(input=inputs):
                buffer = io.StringIO()
                with patch("builtins.input", side_effect=inputs), redirect_stdout(buffer):
                    main()
                self.assertEqual(buffer.getvalue().strip("\n"), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        main()

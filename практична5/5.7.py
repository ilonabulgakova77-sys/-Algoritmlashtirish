"""Задача 5.7. Пора року за номером місяця.

Запуск програми:  python 5.7.py
Запуск тестів:    python 5.7.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    month = int(input())
    if month == 12 or 1 <= month <= 2:
        print("зима")
    elif 3 <= month <= 5:
        print("весна")
    elif 6 <= month <= 8:
        print("літо")
    elif 9 <= month <= 11:
        print("осінь")
    else:
        print("помилка")


class Test(unittest.TestCase):
    CASES = [
        ('1', 'зима'),
        ('4', 'весна'),
        ('13', 'помилка'),
        ('12', 'зима'),
        ('0', 'помилка'),
        ('2', 'зима'),
        ('3', 'весна'),
        ('5', 'весна'),
        ('6', 'літо'),
        ('8', 'літо'),
        ('9', 'осінь'),
        ('11', 'осінь'),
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

"""Задача 5.4. Чверть координатної площини.

Запуск програми:  python 5.4.py
Запуск тестів:    python 5.4.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    x, y = map(float, input().split())
    if x == 0 and y == 0:
        print("початок")
    elif x == 0:
        print("на осі OY")
    elif y == 0:
        print("на осі OX")
    elif x > 0 and y > 0:
        print("I")
    elif x < 0 and y > 0:
        print("II")
    elif x < 0 and y < 0:
        print("III")
    else:
        print("IV")


class Test(unittest.TestCase):
    CASES = [
        ('3 4', 'I'),
        ('-2 5', 'II'),
        ('0 7', 'на осі OY'),
        ('0 0', 'початок'),
        ('-3 -4', 'III'),
        ('5 -1', 'IV'),
        ('6 0', 'на осі OX'),
        ('0 -3', 'на осі OY'),
        ('-4 0', 'на осі OX'),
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

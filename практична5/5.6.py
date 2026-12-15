"""Задача 5.6. Оцінка ECTS за 100-бальною шкалою.

Запуск програми:  python 5.6.py
Запуск тестів:    python 5.6.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    score = int(input())
    if score < 0 or score > 100:
        print("помилка")
    elif score >= 90:
        print("A")
    elif score >= 82:
        print("B")
    elif score >= 74:
        print("C")
    elif score >= 64:
        print("D")
    elif score >= 60:
        print("E")
    elif score >= 35:
        print("FX")
    else:
        print("F")


class Test(unittest.TestCase):
    CASES = [
        ('95', 'A'),
        ('60', 'E'),
        ('40', 'FX'),
        ('12', 'F'),
        ('100', 'A'),
        ('90', 'A'),
        ('89', 'B'),
        ('82', 'B'),
        ('81', 'C'),
        ('74', 'C'),
        ('73', 'D'),
        ('64', 'D'),
        ('63', 'E'),
        ('59', 'FX'),
        ('35', 'FX'),
        ('34', 'F'),
        ('0', 'F'),
        ('101', 'помилка'),
        ('-1', 'помилка'),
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

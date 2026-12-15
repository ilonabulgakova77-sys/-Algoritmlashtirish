"""Задача 5.10. Право на пільговий проїзд.

Запуск програми:  python 5.10.py
Запуск тестів:    python 5.10.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    age_text, sex = input().split()
    age = int(age_text)
    sex = sex.lower()
    if age < 0 or sex not in ("ч", "ж"):
        print("помилка")
    elif age < 18:
        print("так")
    elif sex == "ж" and age >= 60:
        print("так")
    elif sex == "ч" and age >= 65:
        print("так")
    else:
        print("ні")


class Test(unittest.TestCase):
    CASES = [
        ('12 ч', 'так'),
        ('30 ж', 'ні'),
        ('62 ж', 'так'),
        ('62 ч', 'ні'),
        ('17 ч', 'так'),
        ('18 ч', 'ні'),
        ('59 ж', 'ні'),
        ('60 ж', 'так'),
        ('64 ч', 'ні'),
        ('65 ч', 'так'),
        ('0 ж', 'так'),
        ('40 x', 'помилка'),
        ('-1 ж', 'помилка'),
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

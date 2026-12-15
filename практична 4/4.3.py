"""Задача 4.3. Хвилини у повні доби, години і хвилини.

Запуск програми:  python 4.3.py
Запуск тестів:    python 4.3.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    minutes = int(input())
    days = minutes // 1440
    hours = minutes % 1440 // 60
    mins = minutes % 60
    print(f"{days} діб {hours} год {mins} хв")


class Test(unittest.TestCase):
    CASES = [
        ('1500', '1 діб 1 год 0 хв'),
        ('0', '0 діб 0 год 0 хв'),
        ('59', '0 діб 0 год 59 хв'),
        ('1440', '1 діб 0 год 0 хв'),
        ('10000', '6 діб 22 год 40 хв'),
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

"""Задача 5.2. Знак цілого числа.

Запуск програми:  python 5.2.py
Запуск тестів:    python 5.2.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    if n > 0:
        print("додатне")
    elif n < 0:
        print("від'ємне")
    else:
        print("нуль")


class Test(unittest.TestCase):
    CASES = [
        ('-7', "від'ємне"),
        ('0', 'нуль'),
        ('12', 'додатне'),
        ('1', 'додатне'),
        ('-1', "від'ємне"),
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

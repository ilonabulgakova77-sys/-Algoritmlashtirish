"""Задача 6.10. Досконале число.

Запуск програми:  python 6.10.py
Запуск тестів:    python 6.10.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    if n < 1:
        print("помилка")
    else:
        s = 0
        res = ""
        for i in range(1, n):
            if n % i == 0:
                s += i
                if res != "":
                    res = res + "+"
                res = res + str(i)
        if s == n:
            print(f"досконале ({res})")
        else:
            print("не досконале")


class Test(unittest.TestCase):
    CASES = [
        ('6', 'досконале (1+2+3)'),
        ('28', 'досконале (1+2+4+7+14)'),
        ('12', 'не досконале'),
        ('1', 'не досконале'),
        ('2', 'не досконале'),
        ('8', 'не досконале'),
        ('24', 'не досконале'),
        ('496', 'досконале (1+2+4+8+16+31+62+124+248)'),
        ('0', 'помилка'),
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

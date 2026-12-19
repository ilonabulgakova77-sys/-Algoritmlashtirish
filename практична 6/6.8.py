"""Задача 6.8. Факторіал n! та сума 1! + 2! + ... + n!.

Запуск програми:  python 6.8.py
Запуск тестів:    python 6.8.py test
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
        f = 1
        s = 0
        for i in range(1, n + 1):
            f *= i
            s += f
        print(f"{n}! = {f}, сума = {s}")


class Test(unittest.TestCase):
    CASES = [
        ('5', '5! = 120, сума = 153'),
        ('1', '1! = 1, сума = 1'),
        ('2', '2! = 2, сума = 3'),
        ('3', '3! = 6, сума = 9'),
        ('10', '10! = 3628800, сума = 4037913'),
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

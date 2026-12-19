"""Задача 6.7. Перші n чисел Фібоначчі та їхня сума.

Запуск програми:  python 6.7.py
Запуск тестів:    python 6.7.py test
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
        a = 0
        b = 1
        s = 0
        res = ""
        for _ in range(n):
            res = res + str(a) + " "
            s += a
            a, b = b, a + b
        print(f"{res.strip()}, сума = {s}")


class Test(unittest.TestCase):
    CASES = [
        ('7', '0 1 1 2 3 5 8, сума = 20'),
        ('1', '0, сума = 0'),
        ('2', '0 1, сума = 1'),
        ('3', '0 1 1, сума = 2'),
        ('10', '0 1 1 2 3 5 8 13 21 34, сума = 88'),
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

"""Задача 4.7. Циклічний зсув цифр чотирицифрового числа уліво.

Запуск програми:  python 4.7.py
Запуск тестів:    python 4.7.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    first = n // 1000
    rest = n % 1000
    print(rest * 10 + first)


class Test(unittest.TestCase):
    CASES = [
        ('1234', '2341'),
        ('1111', '1111'),
        ('9876', '8769'),
        ('1000', '1'),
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

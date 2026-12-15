"""Задача 4.4. Обмін першої й останньої цифр трицифрового числа.

Запуск програми:  python 4.4.py
Запуск тестів:    python 4.4.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    a = n // 100
    b = n // 10 % 10
    c = n % 10
    print(c * 100 + b * 10 + a)


class Test(unittest.TestCase):
    CASES = [
        ('473', '374'),
        ('121', '121'),
        ('100', '1'),
        ('120', '21'),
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

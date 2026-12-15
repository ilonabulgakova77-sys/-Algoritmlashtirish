"""Задача 4.9. Двоцифрове число навпаки та сума обох чисел.

Запуск програми:  python 4.9.py
Запуск тестів:    python 4.9.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    a = n // 10
    b = n % 10
    rev = b * 10 + a
    print(f"{rev}, сума = {n + rev}")


class Test(unittest.TestCase):
    CASES = [
        ('38', '83, сума = 121'),
        ('12', '21, сума = 33'),
        ('99', '99, сума = 198'),
        ('10', '1, сума = 11'),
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

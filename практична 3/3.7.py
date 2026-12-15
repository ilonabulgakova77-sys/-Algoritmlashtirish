"""Задача 3.7. Вклад через 3 роки за складними відсотками.

Запуск програми:  python 3.7.py
Запуск тестів:    python 3.7.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    amount, rate = map(float, input().split())
    result = amount * (1 + rate / 100) ** 3
    print(f"{result:.2f}")


class Test(unittest.TestCase):
    CASES = [
        ('1000 10', '1331.00'),
        ('500 0', '500.00'),
        ('2000 5', '2315.25'),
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

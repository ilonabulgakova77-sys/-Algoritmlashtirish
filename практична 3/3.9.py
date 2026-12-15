"""Задача 3.9. НСД і НСК двох цілих чисел.

Запуск програми:  python 3.9.py
Запуск тестів:    python 3.9.py test
"""
import io
import math
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    a, b = map(int, input().split())
    g = math.gcd(a, b)
    l = a * b // g
    print(f"НСД = {g}, НСК = {l}")


class Test(unittest.TestCase):
    CASES = [
        ('12 18', 'НСД = 6, НСК = 36'),
        ('7 13', 'НСД = 1, НСК = 91'),
        ('5 5', 'НСД = 5, НСК = 5'),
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

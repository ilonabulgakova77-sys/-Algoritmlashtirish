"""Задача 3.5. Відстань між двома точками.

Запуск програми:  python 3.5.py
Запуск тестів:    python 3.5.py test
"""
import io
import math
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    x1, y1, x2, y2 = map(float, input().split())
    d = math.hypot(x2 - x1, y2 - y1)
    print(f"d = {d:.2f}")


class Test(unittest.TestCase):
    CASES = [
        ('0 0 3 4', 'd = 5.00'),
        ('-1 -1 2 3', 'd = 5.00'),
        ('1 1 1 1', 'd = 0.00'),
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

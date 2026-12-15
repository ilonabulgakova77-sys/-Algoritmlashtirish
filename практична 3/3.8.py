"""Задача 3.8. Індекс маси тіла.

Запуск програми:  python 3.8.py
Запуск тестів:    python 3.8.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    m, h = map(float, input().split())
    imt = m / h ** 2
    print(f"IMT = {imt:.2f}")


class Test(unittest.TestCase):
    CASES = [
        ('70 1.75', 'IMT = 22.86'),
        ('100 2', 'IMT = 25.00'),
        ('50 1.60', 'IMT = 19.53'),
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

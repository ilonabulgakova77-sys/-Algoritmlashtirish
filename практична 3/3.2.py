"""Задача 3.2. Секунди у форматі год:хв:сек.

Запуск програми:  python 3.2.py
Запуск тестів:    python 3.2.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    total = int(input())
    h = total // 3600
    m = total % 3600 // 60
    s = total % 60
    print(f"{h}:{m:02}:{s:02}")


class Test(unittest.TestCase):
    CASES = [
        ('3725', '1:02:05'),
        ('0', '0:00:00'),
        ('59', '0:00:59'),
        ('3600', '1:00:00'),
        ('86399', '23:59:59'),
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

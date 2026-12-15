"""Задача 4.6. Копійки у гривні та копійки.

Запуск програми:  python 4.6.py
Запуск тестів:    python 4.6.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    kop = int(input())
    uah = kop // 100
    rest = kop % 100
    print(f"{uah} грн {rest:02} коп")


class Test(unittest.TestCase):
    CASES = [
        ('1205', '12 грн 05 коп'),
        ('5', '0 грн 05 коп'),
        ('100', '1 грн 00 коп'),
        ('99999', '999 грн 99 коп'),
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

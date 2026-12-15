"""Задача 4.8. Сантиметри у метри й сантиметри та повні дюйми.

Запуск програми:  python 4.8.py
Запуск тестів:    python 4.8.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    cm = int(input())
    m = cm // 100
    rest = cm % 100
    inches = cm * 100 // 254  # 1 дюйм = 2.54 см = 254/100 см (без дійсних чисел)
    print(f"{m} м {rest} см, {inches} дюймів")


class Test(unittest.TestCase):
    CASES = [
        ('375', '3 м 75 см, 147 дюймів'),
        ('254', '2 м 54 см, 100 дюймів'),
        ('0', '0 м 0 см, 0 дюймів'),
        ('2', '0 м 2 см, 0 дюймів'),
        ('100', '1 м 0 см, 39 дюймів'),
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

"""Задача 3.10. Вартість розмов з ПДВ.

Запуск програми:  python 3.10.py
Запуск тестів:    python 3.10.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    minutes, price, vat_percent = map(float, input().split())
    base = minutes * price
    vat = base * vat_percent / 100
    total = base + vat
    print(f"без ПДВ: {base:.2f}")
    print(f"ПДВ:     {vat:.2f}")
    print(f"разом:   {total:.2f}")


class Test(unittest.TestCase):
    CASES = [
        ('120 0.5 20', 'без ПДВ: 60.00\nПДВ:     12.00\nразом:   72.00'),
        ('0 0.5 20', 'без ПДВ: 0.00\nПДВ:     0.00\nразом:   0.00'),
        ('10 1.5 0', 'без ПДВ: 15.00\nПДВ:     0.00\nразом:   15.00'),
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

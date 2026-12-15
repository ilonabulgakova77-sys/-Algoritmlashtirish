"""Задача 5.9. Доплата за багаж.

Запуск програми:  python 5.9.py
Запуск тестів:    python 5.9.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def fmt(x):
    """Ціле число виводить без дробової частини, дробове - з 2 знаками."""
    if x == int(x):
        return str(int(x))
    return f"{x:.2f}"


def main():
    weight_text, ticket = input().split()
    weight = float(weight_text)
    if weight < 0:
        print("помилка: вага не може бути від'ємною")
    elif ticket == "econom" or ticket == "business":
        norm = 20 if ticket == "econom" else 30
        if weight > norm:
            print(fmt((weight - norm) * 15))
        else:
            print(0)
    else:
        print("помилка: невідомий клас")


class Test(unittest.TestCase):
    CASES = [
        ('18 econom', '0'),
        ('25 econom', '75'),
        ('35 business', '75'),
        ('30 business', '0'),
        ('20 econom', '0'),
        ('20.5 econom', '7.50'),
        ('31 business', '15'),
        ('0 econom', '0'),
        ('10 first', 'помилка: невідомий клас'),
        ('-5 econom', "помилка: вага не може бути від'ємною"),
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

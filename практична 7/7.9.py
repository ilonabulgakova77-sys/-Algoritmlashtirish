"""Задача 7.9. Шифр Цезаря для латиниці.

Запуск програми:  python 7.9.py
Запуск тестів:    python 7.9.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    s = input()
    k = int(input())
    res = ""
    for ch in s:
        if "a" <= ch <= "z":
            res += chr((ord(ch) - ord("a") + k) % 26 + ord("a"))
        elif "A" <= ch <= "Z":
            res += chr((ord(ch) - ord("A") + k) % 26 + ord("A"))
        else:
            res += ch
    q = '"'
    print(q + res + q)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['Hello, World!', '3'], '"Khoor, Zruog!"'),
        (['abc xyz', '3'], '"def abc"'),
        (['XYZ', '3'], '"ABC"'),
        (['Hello, World!', '0'], '"Hello, World!"'),
        (['Khoor, Zruog!', '-3'], '"Hello, World!"'),
        (['abc', '26'], '"abc"'),
        (['abc', '29'], '"def"'),
        (['Привіт 123', '5'], '"Привіт 123"'),
        (['', '5'], '""'),
    ]

    def test_cases(self):
        for inputs, expected in self.CASES:
            with self.subTest(input=inputs):
                buffer = io.StringIO()
                with patch("builtins.input", side_effect=inputs), redirect_stdout(buffer):
                    main()
                self.assertEqual(buffer.getvalue().strip("\n"), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        main()

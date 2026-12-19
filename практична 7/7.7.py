"""Задача 7.7. Заміна цифр на # і кількість замін.

Запуск програми:  python 7.7.py
Запуск тестів:    python 7.7.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    s = input()
    res = ""
    count = 0
    for ch in s:
        if ch in "0123456789":
            res += "#"
            count += 1
        else:
            res += ch
    q = '"'
    print(f"{q}{res}{q}, замін {count}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['тел. 380-67-123'], '"тел. ###-##-###", замін 8'),
        (['abc'], '"abc", замін 0'),
        (['2024'], '"####", замін 4'),
        ([''], '"", замін 0'),
        (['a1b2'], '"a#b#", замін 2'),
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

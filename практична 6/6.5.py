"""Задача 6.5. Усі дільники числа та їхня кількість.

Запуск програми:  python 6.5.py
Запуск тестів:    python 6.5.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def plural(k, one, few, many):
    """Правильна форма слова після числа: 1 дільник, 2 дільники, 5 дільників."""
    if k % 100 in (11, 12, 13, 14) or k % 10 == 0 or k % 10 >= 5:
        return many
    if k % 10 == 1:
        return one
    return few


def main():
    n = int(input())
    if n < 1:
        print("помилка")
    else:
        res = ""
        count = 0
        for i in range(1, n + 1):
            if n % i == 0:
                res = res + str(i) + " "
                count += 1
        word = plural(count, "дільник", "дільники", "дільників")
        print(f"{res.strip()} ({count} {word})")


class Test(unittest.TestCase):
    CASES = [
        ('12', '1 2 3 4 6 12 (6 дільників)'),
        ('1', '1 (1 дільник)'),
        ('7', '1 7 (2 дільники)'),
        ('4', '1 2 4 (3 дільники)'),
        ('16', '1 2 4 8 16 (5 дільників)'),
        ('36', '1 2 3 4 6 9 12 18 36 (9 дільників)'),
        ('0', 'помилка'),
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

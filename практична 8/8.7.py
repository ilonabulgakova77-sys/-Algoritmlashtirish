"""Задача 8.7. Видалення від'ємних елементів.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.7.py
Запуск тестів:    python 8.7.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


ERR = "помилка: потрібні цілі числа"


def read_list(text):
    """Перетворює рядок «1 -5 3» на список цілих. Якщо є не число - повертає None."""
    try:
        return list(map(int, text.split()))
    except ValueError:
        return None


def main():
    a = read_list(input())
    if a is None:
        print(ERR)
    else:
        removed = 0
        i = 0
        while i < len(a):
            if a[i] < 0:
                del a[i]
                removed += 1
            else:
                i += 1
        print(f"{a}, видалено {removed}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 -5 3 -2'], '[1, 3], видалено 2'),
        (['1 2'], '[1, 2], видалено 0'),
        (['-1 -2 -3'], '[], видалено 3'),
        ([''], '[], видалено 0'),
        (['0 -1 0'], '[0, 0], видалено 1'),
        (['-1 -1 5'], '[5], видалено 2'),
        (['1 a 3'], 'помилка: потрібні цілі числа'),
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

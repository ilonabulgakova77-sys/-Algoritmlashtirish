"""Задача 8.8. Циклічний зсув уліво на k позицій.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.8.py
Запуск тестів:    python 8.8.py test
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
    k_text = input()
    try:
        k = int(k_text)
    except ValueError:
        k = None
    if a is None or k is None:
        print(ERR)
    elif not a:
        print([])
    else:
        k = k % len(a)
        print(a[k:] + a[:k])


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 2 3 4 5', '2'], '[3, 4, 5, 1, 2]'),
        (['1 2 3 4 5', '0'], '[1, 2, 3, 4, 5]'),
        (['1 2 3 4 5', '5'], '[1, 2, 3, 4, 5]'),
        (['1 2 3 4 5', '7'], '[3, 4, 5, 1, 2]'),
        (['1 2 3 4 5', '-1'], '[5, 1, 2, 3, 4]'),
        (['', '3'], '[]'),
        (['9', '4'], '[9]'),
        (['1 a', '2'], 'помилка: потрібні цілі числа'),
        (['1 2 3', 'x'], 'помилка: потрібні цілі числа'),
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

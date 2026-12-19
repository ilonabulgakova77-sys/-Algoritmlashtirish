"""Задача 8.2. Максимум і мінімум з індексами.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.2.py
Запуск тестів:    python 8.2.py test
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
    elif not a:
        print("список порожній")
    else:
        imax = 0
        imin = 0
        for i in range(1, len(a)):
            if a[i] > a[imax]:
                imax = i
            if a[i] < a[imin]:
                imin = i
        print(f"max={a[imax]} (індекс {imax}), min={a[imin]} (індекс {imin})")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 9 1 9'], 'max=9 (індекс 1), min=1 (індекс 2)'),
        (['5'], 'max=5 (індекс 0), min=5 (індекс 0)'),
        (['-1 -5 -3'], 'max=-1 (індекс 0), min=-5 (індекс 1)'),
        (['2 2 2'], 'max=2 (індекс 0), min=2 (індекс 0)'),
        (['1 -5 3 0 7 -2'], 'max=7 (індекс 4), min=-5 (індекс 1)'),
        ([''], 'список порожній'),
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

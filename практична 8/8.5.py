"""Задача 8.5. Список навпаки (без [::-1] і reverse).

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.5.py
Запуск тестів:    python 8.5.py test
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
        res = []
        for i in range(len(a) - 1, -1, -1):
            res.append(a[i])
        print(res)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 2 3 4'], '[4, 3, 2, 1]'),
        ([''], '[]'),
        (['7'], '[7]'),
        (['1 2 3'], '[3, 2, 1]'),
        (['-1 0 5'], '[5, 0, -1]'),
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

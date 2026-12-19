"""Задача 8.6. Реверс на місці.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.6.py
Запуск тестів:    python 8.6.py test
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
        original_id = id(a)
        i = 0
        j = len(a) - 1
        while i < j:
            a[i], a[j] = a[j], a[i]
            i += 1
            j -= 1
        same = "так" if id(a) == original_id else "ні"
        print(f"{a}, той самий список: {same}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 2 3 4 5'], '[5, 4, 3, 2, 1], той самий список: так'),
        (['1 2 3 4'], '[4, 3, 2, 1], той самий список: так'),
        (['1 2'], '[2, 1], той самий список: так'),
        (['1'], '[1], той самий список: так'),
        ([''], '[], той самий список: так'),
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

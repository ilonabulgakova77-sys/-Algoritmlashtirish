"""Задача 8.3. Додатні, від'ємні й нульові елементи.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.3.py
Запуск тестів:    python 8.3.py test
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
        pos = 0
        neg = 0
        zero = 0
        for x in a:
            if x > 0:
                pos += 1
            elif x < 0:
                neg += 1
            else:
                zero += 1
        print(f"додатних {pos}, від'ємних {neg}, нулів {zero}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 -5 0 7 -2'], "додатних 2, від'ємних 2, нулів 1"),
        (['0 0 0'], "додатних 0, від'ємних 0, нулів 3"),
        (['5 6 7'], "додатних 3, від'ємних 0, нулів 0"),
        (['-1 -2'], "додатних 0, від'ємних 2, нулів 0"),
        ([''], "додатних 0, від'ємних 0, нулів 0"),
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

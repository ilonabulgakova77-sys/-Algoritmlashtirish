"""Задача 8.1. Сума, добуток, кількість і середнє арифметичне.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.1.py
Запуск тестів:    python 8.1.py test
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
        s = 0
        p = 1
        for x in a:
            s += x
            p *= x
        print(f"сума {s}, добуток {p}, n={len(a)}, середнє {s / len(a):.2f}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 2 3 4'], 'сума 10, добуток 24, n=4, середнє 2.50'),
        (['5'], 'сума 5, добуток 5, n=1, середнє 5.00'),
        (['1 -5 3 0 7 -2'], 'сума 4, добуток 0, n=6, середнє 0.67'),
        (['-2 -3'], 'сума -5, добуток 6, n=2, середнє -2.50'),
        (['0 0'], 'сума 0, добуток 0, n=2, середнє 0.00'),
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

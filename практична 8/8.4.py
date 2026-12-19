"""Задача 8.4. Суми елементів з парними та непарними індексами.

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.4.py
Запуск тестів:    python 8.4.py test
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
        even = 0
        odd = 0
        for i in range(len(a)):
            if i % 2 == 0:
                even += a[i]
            else:
                odd += a[i]
        print(f"парні індекси {even}, непарні {odd}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['10 20 30 40'], 'парні індекси 40, непарні 60'),
        (['5'], 'парні індекси 5, непарні 0'),
        (['1 2 3'], 'парні індекси 4, непарні 2'),
        (['-1 -2 -3 -4'], 'парні індекси -4, непарні -6'),
        ([''], 'парні індекси 0, непарні 0'),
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

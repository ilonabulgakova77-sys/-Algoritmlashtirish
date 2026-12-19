"""Задача 8.10. Злиття двох відсортованих списків (без sort/sorted).

Ввід: числа через пробіл в одному рядку, наприклад  1 -5 3 0 7 -2
Запуск програми:  python 8.10.py
Запуск тестів:    python 8.10.py test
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


def is_sorted(x):
    """True, якщо список упорядкований за неспаданням."""
    for i in range(1, len(x)):
        if x[i - 1] > x[i]:
            return False
    return True


def main():
    a = read_list(input())
    b = read_list(input())
    if a is None or b is None:
        print(ERR)
    elif not is_sorted(a) or not is_sorted(b):
        print("помилка: списки мають бути відсортовані")
    else:
        res = []
        i = 0
        j = 0
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                res.append(a[i])
                i += 1
            else:
                res.append(b[j])
                j += 1
        while i < len(a):
            res.append(a[i])
            i += 1
        while j < len(b):
            res.append(b[j])
            j += 1
        print(res)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['1 3 5', '2 3 8'], '[1, 2, 3, 3, 5, 8]'),
        (['', '1 2'], '[1, 2]'),
        (['1 2', ''], '[1, 2]'),
        (['', ''], '[]'),
        (['1 2 3', '4 5 6'], '[1, 2, 3, 4, 5, 6]'),
        (['4 5 6', '1 2 3'], '[1, 2, 3, 4, 5, 6]'),
        (['-3 0', '-5 -1 2'], '[-5, -3, -1, 0, 2]'),
        (['1 1', '1'], '[1, 1, 1]'),
        (['3 1', '2'], 'помилка: списки мають бути відсортовані'),
        (['1 a', '2'], 'помилка: потрібні цілі числа'),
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

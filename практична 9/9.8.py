"""Задача 9.8. Сортування рядків за сумою елементів.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.8.py
Запуск тестів:    python 9.8.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


ERR = "помилка: некоректні дані матриці"
ERR_SQ = "помилка: матриця не квадратна"


def read_matrix():
    """Читає «m n» та m рядків по n цілих. Якщо дані некоректні - повертає None."""
    try:
        m, n = map(int, input().split())
        if m < 1 or n < 1:
            return None
        a = []
        for _ in range(m):
            row = list(map(int, input().split()))
            if len(row) != n:
                return None
            a.append(row)
        return a
    except (ValueError, EOFError):
        return None


def print_matrix(a):
    """Виводить матрицю рівними стовпчиками."""
    for row in a:
        print("".join(f"{x:4d}" for x in row))


def main():
    a = read_matrix()
    if a is None:
        print(ERR)
        return
    for i in range(1, len(a)):
        current = a[i]
        key = sum(current)
        j = i - 1
        while j >= 0 and sum(a[j]) > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = current
    print_matrix(a)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '7 8 9', '1 2 3', '4 5 6'], '   1   2   3\n   4   5   6\n   7   8   9'),
        (['3 3', '1 2 3', '4 5 6', '7 8 9'], '   1   2   3\n   4   5   6\n   7   8   9'),
        (['3 2', '3 1', '2 2', '0 4'], '   3   1\n   2   2\n   0   4'),
        (['3 1', '5', '-1', '3'], '  -1\n   3\n   5'),
        (['2 2', '10 10', '1 1'], '   1   1\n  10  10'),
        (['3 2', '4 0', '1 1', '0 0'], '   0   0\n   1   1\n   4   0'),
        (['0 3'], 'помилка: некоректні дані матриці'),
        (['2 2', '1 2', '3'], 'помилка: некоректні дані матриці'),
    ]

    def test_cases(self):
        for inputs, expected in self.CASES:
            with self.subTest(input=inputs):
                lines = iter(inputs)

                def fake_input(prompt=""):
                    try:
                        return next(lines)
                    except StopIteration:
                        raise EOFError  # як при закінченні вводу з клавіатури

                buffer = io.StringIO()
                with patch("builtins.input", fake_input), redirect_stdout(buffer):
                    main()
                self.assertEqual(buffer.getvalue().strip("\n"), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        main()

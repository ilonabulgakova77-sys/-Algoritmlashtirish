"""Задача 9.5. Суми елементів вище та нижче головної діагоналі.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.5.py
Запуск тестів:    python 9.5.py test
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


def main():
    a = read_matrix()
    if a is None:
        print(ERR)
        return
    n = len(a)
    if n != len(a[0]):
        print(ERR_SQ)
        return
    above = 0
    below = 0
    for i in range(n):
        for j in range(n):
            if j > i:
                above += a[i][j]
            elif j < i:
                below += a[i][j]
    print(f"вище = {above}, нижче = {below}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '1 2 3', '4 5 6', '7 8 9'], 'вище = 11, нижче = 19'),
        (['1 1', '7'], 'вище = 0, нижче = 0'),
        (['2 2', '1 2', '3 4'], 'вище = 2, нижче = 3'),
        (['4 4', '1 2 3 4', '5 6 7 8', '9 10 11 12', '13 14 15 16'], 'вище = 36, нижче = 66'),
        (['2 3', '1 2 3', '4 5 6'], 'помилка: матриця не квадратна'),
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

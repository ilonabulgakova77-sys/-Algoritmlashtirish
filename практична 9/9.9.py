"""Задача 9.9. Поворот квадратної матриці на 90° за годинниковою стрілкою.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.9.py
Запуск тестів:    python 9.9.py test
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
    n = len(a)
    if n != len(a[0]):
        print(ERR_SQ)
        return
    res = []
    for i in range(n):
        new_row = []
        for j in range(n):
            new_row.append(a[n - 1 - j][i])
        res.append(new_row)
    print_matrix(res)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '1 2 3', '4 5 6', '7 8 9'], '   7   4   1\n   8   5   2\n   9   6   3'),
        (['1 1', '1'], '   1'),
        (['2 2', '1 2', '3 4'], '   3   1\n   4   2'),
        (['4 4', '1 2 3 4', '5 6 7 8', '9 10 11 12', '13 14 15 16'], '  13   9   5   1\n  14  10   6   2\n  15  11   7   3\n  16  12   8   4'),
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

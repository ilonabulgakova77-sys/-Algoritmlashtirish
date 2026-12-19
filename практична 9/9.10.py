"""Задача 9.10. Добуток двох матриць.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.10.py
Запуск тестів:    python 9.10.py test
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
    b = read_matrix()
    if b is None:
        print(ERR)
        return
    m = len(a)
    k = len(a[0])
    n = len(b[0])
    if k != len(b):
        print("помилка: розміри несумісні")
        return
    res = []
    for i in range(m):
        new_row = []
        for j in range(n):
            s = 0
            for t in range(k):
                s += a[i][t] * b[t][j]
            new_row.append(s)
        res.append(new_row)
    print_matrix(res)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['2 2', '1 2', '3 4', '2 2', '5 6', '7 8'], '  19  22\n  43  50'),
        (['1 2', '1 2', '2 1', '3', '4'], '  11'),
        (['2 3', '1 2 3', '4 5 6', '3 2', '7 8', '9 10', '11 12'], '  58  64\n 139 154'),
        (['2 2', '1 0', '0 1', '2 2', '5 6', '7 8'], '   5   6\n   7   8'),
        (['1 1', '-1', '1 1', '-1'], '   1'),
        (['2 2', '1 2', '3 4', '3 1', '1', '2', '3'], 'помилка: розміри несумісні'),
        (['1 2', '1 2', '0 2'], 'помилка: некоректні дані матриці'),
        (['0 1'], 'помилка: некоректні дані матриці'),
        (['2 2', '1 2', '3 4', '2 2', '1 2'], 'помилка: некоректні дані матриці'),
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

"""Задача 9.1. Сума, максимум і мінімум матриці з позиціями.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.1.py
Запуск тестів:    python 9.1.py test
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
    total = 0
    imax = jmax = imin = jmin = 0
    for i in range(len(a)):
        for j in range(len(a[i])):
            total += a[i][j]
            if a[i][j] > a[imax][jmax]:
                imax, jmax = i, j
            if a[i][j] < a[imin][jmin]:
                imin, jmin = i, j
    print(f"max={a[imax][jmax]} ({imax},{jmax}), min={a[imin][jmin]} ({imin},{jmin}), сума={total}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '1 2 3', '4 5 6', '7 8 9'], 'max=9 (2,2), min=1 (0,0), сума=45'),
        (['1 1', '5'], 'max=5 (0,0), min=5 (0,0), сума=5'),
        (['2 2', '3 9', '9 1'], 'max=9 (0,1), min=1 (1,1), сума=22'),
        (['1 3', '-1 -5 -3'], 'max=-1 (0,0), min=-5 (0,1), сума=-9'),
        (['2 2', '2 2', '2 2'], 'max=2 (0,0), min=2 (0,0), сума=8'),
        (['1 2', '0 0'], 'max=0 (0,0), min=0 (0,0), сума=0'),
        (['0 3'], 'помилка: некоректні дані матриці'),
        (['2 2', '1 2', '3'], 'помилка: некоректні дані матриці'),
        (['a b'], 'помилка: некоректні дані матриці'),
        (['2 2', '1 x', '3 4'], 'помилка: некоректні дані матриці'),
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

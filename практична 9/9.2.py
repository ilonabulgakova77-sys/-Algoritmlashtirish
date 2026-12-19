"""Задача 9.2. Суми рядків і стовпців.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.2.py
Запуск тестів:    python 9.2.py test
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
    rows = ""
    for row in a:
        rows = rows + " " + str(sum(row))
    cols = ""
    for j in range(len(a[0])):
        s = 0
        for i in range(len(a)):
            s += a[i][j]
        cols = cols + " " + str(s)
    print("рядки:" + rows)
    print("стовпці:" + cols)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '1 2 3', '4 5 6', '7 8 9'], 'рядки: 6 15 24\nстовпці: 12 15 18'),
        (['2 3', '1 2 3', '4 5 6'], 'рядки: 6 15\nстовпці: 5 7 9'),
        (['1 1', '-4'], 'рядки: -4\nстовпці: -4'),
        (['3 1', '1', '2', '3'], 'рядки: 1 2 3\nстовпці: 6'),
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

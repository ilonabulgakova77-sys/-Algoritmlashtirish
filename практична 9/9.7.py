"""Задача 9.7. Обмін двох рядків, потім двох стовпців.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.7.py
Запуск тестів:    python 9.7.py test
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
    try:
        r1, r2 = map(int, input().split())
        c1, c2 = map(int, input().split())
    except (ValueError, EOFError):
        print(ERR)
        return
    m = len(a)
    n = len(a[0])
    if not (0 <= r1 < m and 0 <= r2 < m and 0 <= c1 < n and 0 <= c2 < n):
        print("помилка: індекс поза межами матриці")
        return
    a[r1], a[r2] = a[r2], a[r1]
    print("після обміну рядків:")
    print_matrix(a)
    for row in a:
        row[c1], row[c2] = row[c2], row[c1]
    print("після обміну стовпців:")
    print_matrix(a)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '1 2 3', '4 5 6', '7 8 9', '0 2', '0 1'], 'після обміну рядків:\n   7   8   9\n   4   5   6\n   1   2   3\nпісля обміну стовпців:\n   8   7   9\n   5   4   6\n   2   1   3'),
        (['3 3', '1 2 3', '4 5 6', '7 8 9', '1 1', '2 2'], 'після обміну рядків:\n   1   2   3\n   4   5   6\n   7   8   9\nпісля обміну стовпців:\n   1   2   3\n   4   5   6\n   7   8   9'),
        (['2 2', '1 2', '3 4', '0 1', '0 1'], 'після обміну рядків:\n   3   4\n   1   2\nпісля обміну стовпців:\n   4   3\n   2   1'),
        (['2 3', '1 2 3', '4 5 6', '0 1', '0 2'], 'після обміну рядків:\n   4   5   6\n   1   2   3\nпісля обміну стовпців:\n   6   5   4\n   3   2   1'),
        (['3 3', '1 2 3', '4 5 6', '7 8 9', '0 3', '0 1'], 'помилка: індекс поза межами матриці'),
        (['3 3', '1 2 3', '4 5 6', '7 8 9', '0 1', '0 5'], 'помилка: індекс поза межами матриці'),
        (['3 3', '1 2 3', '4 5 6', '7 8 9', '-1 0', '0 1'], 'помилка: індекс поза межами матриці'),
        (['3 3', '1 2 3', '4 5 6', '7 8 9', 'a b', '0 1'], 'помилка: некоректні дані матриці'),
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

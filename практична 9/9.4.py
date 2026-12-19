"""Задача 9.4. Суми головної та побічної діагоналей.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.4.py
Запуск тестів:    python 9.4.py test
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
    main_sum = 0
    anti_sum = 0
    for i in range(n):
        main_sum += a[i][i]
        anti_sum += a[i][n - 1 - i]
    print(f"головна = {main_sum}, побічна = {anti_sum}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['3 3', '1 2 3', '4 5 6', '7 8 9'], 'головна = 15, побічна = 15'),
        (['1 1', '7'], 'головна = 7, побічна = 7'),
        (['2 2', '1 2', '3 9'], 'головна = 10, побічна = 5'),
        (['3 3', '1 2 3', '4 5 6', '7 8 10'], 'головна = 16, побічна = 15'),
        (['4 4', '1 2 3 4', '5 6 7 8', '9 10 11 12', '13 14 15 16'], 'головна = 34, побічна = 34'),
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

"""Задача 9.6. Додатні, від'ємні й нульові елементи матриці.

Ввід: у першому рядку «m n» (рядки й стовпці), далі m рядків по n чисел через пробіл.
Запуск програми:  python 9.6.py
Запуск тестів:    python 9.6.py test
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
    pos = 0
    neg = 0
    zero = 0
    for row in a:
        for x in row:
            if x > 0:
                pos += 1
            elif x < 0:
                neg += 1
            else:
                zero += 1
    print(f"додатних {pos}, від'ємних {neg}, нулів {zero}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['2 2', '1 -2', '0 5'], "додатних 2, від'ємних 1, нулів 1"),
        (['2 2', '0 0', '0 0'], "додатних 0, від'ємних 0, нулів 4"),
        (['1 1', '-3'], "додатних 0, від'ємних 1, нулів 0"),
        (['2 3', '1 2 3', '4 5 6'], "додатних 6, від'ємних 0, нулів 0"),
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

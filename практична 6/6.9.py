"""Задача 6.9. Прості числа від 2 до n та їхня кількість.

Запуск програми:  python 6.9.py
Запуск тестів:    python 6.9.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def plural(k, one, few, many):
    """Правильна форма слова після числа: 1 дільник, 2 дільники, 5 дільників."""
    if k % 100 in (11, 12, 13, 14) or k % 10 == 0 or k % 10 >= 5:
        return many
    if k % 10 == 1:
        return one
    return few


def main():
    n = int(input())
    if n < 1:
        print("помилка")
    else:
        res = ""
        count = 0
        for j in range(2, n + 1):
            d = 2
            prime = True
            while d * d <= j and prime:
                if j % d == 0:
                    prime = False
                d += 1
            if prime:
                res = res + str(j) + " "
                count += 1
        if count == 0:
            print("простих чисел немає")
        else:
            word = plural(count, "число", "числа", "чисел")
            print(f"{res.strip()} ({count} {word})")


class Test(unittest.TestCase):
    CASES = [
        ('20', '2 3 5 7 11 13 17 19 (8 чисел)'),
        ('2', '2 (1 число)'),
        ('3', '2 3 (2 числа)'),
        ('10', '2 3 5 7 (4 числа)'),
        ('30', '2 3 5 7 11 13 17 19 23 29 (10 чисел)'),
        ('1', 'простих чисел немає'),
        ('0', 'помилка'),
    ]

    def test_cases(self):
        for text, expected in self.CASES:
            with self.subTest(input=text):
                buffer = io.StringIO()
                with patch("builtins.input", return_value=text), redirect_stdout(buffer):
                    main()
                self.assertEqual(buffer.getvalue().strip(), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        main()

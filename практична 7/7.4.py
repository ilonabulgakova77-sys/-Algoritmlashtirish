"""Задача 7.4. Кількість слів і найдовше слово.

Запуск програми:  python 7.4.py
Запуск тестів:    python 7.4.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def plural(k, one, few, many):
    """Правильна форма слова після числа: 1 слово, 2 слова, 5 слів."""
    if k % 100 in (11, 12, 13, 14) or k % 10 == 0 or k % 10 >= 5:
        return many
    if k % 10 == 1:
        return one
    return few


def main():
    words = input().split()
    if not words:
        print("слів немає")
    else:
        longest = words[0]
        for w in words:
            if len(w) > len(longest):
                longest = w
        word = plural(len(words), "слово", "слова", "слів")
        q = '"'
        print(f"{len(words)} {word}, найдовше {q}{longest}{q}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['я вивчаю алгоритмізацію'], '3 слова, найдовше "алгоритмізацію"'),
        (['один'], '1 слово, найдовше "один"'),
        (['a bb cc'], '3 слова, найдовше "bb"'),
        (['  зайві   пробіли  '], '2 слова, найдовше "пробіли"'),
        ([''], 'слів немає'),
        (['а б в г д'], '5 слів, найдовше "а"'),
        (['а а а а а а а а а а а'], '11 слів, найдовше "а"'),
    ]

    def test_cases(self):
        for inputs, expected in self.CASES:
            with self.subTest(input=inputs):
                buffer = io.StringIO()
                with patch("builtins.input", side_effect=inputs), redirect_stdout(buffer):
                    main()
                self.assertEqual(buffer.getvalue().strip("\n"), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        unittest.main(argv=[sys.argv[0], "-v"])
    else:
        main()

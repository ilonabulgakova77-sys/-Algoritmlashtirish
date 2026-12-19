"""Задача 7.10. Найчастіший символ (без пробілів).

Запуск програми:  python 7.10.py
Запуск тестів:    python 7.10.py test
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
    s = input()
    counts = {}
    for ch in s:
        if ch != " ":
            counts[ch] = counts.get(ch, 0) + 1
    if not counts:
        print("немає символів")
    else:
        best = ""
        best_count = 0
        for ch in s:
            if ch != " " and counts[ch] > best_count:
                best = ch
                best_count = counts[ch]
        word = plural(best_count, "раз", "рази", "разів")
        print(f"'{best}', {best_count} {word}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['абракадабра'], "'а', 5 разів"),
        (['aabb'], "'a', 2 рази"),
        (['a b c a'], "'a', 2 рази"),
        (['abc'], "'a', 1 раз"),
        (['   '], 'немає символів'),
        ([''], 'немає символів'),
        (['Aa a'], "'a', 2 рази"),
        (['x  x  y'], "'x', 2 рази"),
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

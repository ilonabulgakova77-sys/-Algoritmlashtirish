"""Задача 7.6. Кількість входжень символу та їхні індекси.

Запуск програми:  python 7.6.py
Запуск тестів:    python 7.6.py test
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
    ch = input()
    if len(ch) != 1:
        print("помилка: потрібен один символ")
    else:
        count = 0
        idx = ""
        for i in range(len(s)):
            if s[i] == ch:
                count += 1
                idx = idx + " " + str(i)
        if count == 0:
            print("0 разів, входжень немає")
        else:
            word = plural(count, "раз", "рази", "разів")
            print(f"{count} {word}, індекси{idx}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['абракадабра', 'а'], '5 разів, індекси 0 3 5 7 10'),
        (['abc', 'z'], '0 разів, входжень немає'),
        (['aaa', 'a'], '3 рази, індекси 0 1 2'),
        (['hello', 'l'], '2 рази, індекси 2 3'),
        (['x', 'x'], '1 раз, індекси 0'),
        (['abc', 'ab'], 'помилка: потрібен один символ'),
        (['abc', ''], 'помилка: потрібен один символ'),
        (['Аа', 'а'], '1 раз, індекси 1'),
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

"""Задача 7.2. Голосні, приголосні та інші символи.

Запуск програми:  python 7.2.py
Запуск тестів:    python 7.2.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    s = input()
    vowels = "аеєиіїоуюя"
    consonants = "бвгґджзйклмнпрстфхцчшщ"
    v = 0
    c = 0
    other = 0
    for ch in s.lower():
        if ch in vowels:
            v += 1
        elif ch in consonants:
            c += 1
        else:
            other += 1
    print(f"голосних {v}, приголосних {c}, інших {other}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['алгоритм і програма'], 'голосних 7, приголосних 10, інших 2'),
        (['ПРОГРАМА'], 'голосних 3, приголосних 5, інших 0'),
        ([''], 'голосних 0, приголосних 0, інших 0'),
        (['123 !?'], 'голосних 0, приголосних 0, інших 6'),
        (['Їжак'], 'голосних 2, приголосних 2, інших 0'),
        (["сім'я"], 'голосних 2, приголосних 2, інших 1'),
        (['Hello'], 'голосних 0, приголосних 0, інших 5'),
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

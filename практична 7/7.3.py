"""Задача 7.3. Паліндром (без урахування регістру, пробілів і знаків).

Запуск програми:  python 7.3.py
Запуск тестів:    python 7.3.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    s = input()
    clean = ""
    for ch in s:
        if ch.isalnum():
            clean += ch.lower()
    if clean == "":
        print("немає символів для перевірки")
    elif clean == clean[::-1]:
        print("так")
    else:
        print("ні")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['А роза упала на лапу Азора'], 'так'),
        (['програма'], 'ні'),
        (['Level'], 'так'),
        (["Madam, I'm Adam"], 'так'),
        (['а'], 'так'),
        (['ab'], 'ні'),
        (['12321'], 'так'),
        (['!!! ...'], 'немає символів для перевірки'),
        ([''], 'немає символів для перевірки'),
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

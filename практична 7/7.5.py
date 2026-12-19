"""Задача 7.5. Видалення зайвих пробілів.

Запуск програми:  python 7.5.py
Запуск тестів:    python 7.5.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    s = input()
    q = '"'
    print(q + " ".join(s.split()) + q)


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (['  два   слова  '], '"два слова"'),
        (['слово'], '"слово"'),
        (['   '], '""'),
        (['a  b   c    d'], '"a b c d"'),
        ([''], '""'),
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

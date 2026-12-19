"""Задача 7.8. Слова з великої літери та абревіатура.

Запуск програми:  python 7.8.py
Запуск тестів:    python 7.8.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    words = input().split()
    if not words:
        print("порожній рядок")
    else:
        title = ""
        abbr = ""
        for w in words:
            title = title + w[0].upper() + w[1:].lower() + " "
            abbr = abbr + w[0].upper()
        q = '"'
        print(f"{q}{title.strip()}{q}, {abbr}")


class Test(unittest.TestCase):
    # (рядки, які вводить користувач, очікуваний вивід)
    CASES = [
        (["організація об'єднаних націй"], '"Організація Об\'єднаних Націй", ООН'),
        (['єдина україна'], '"Єдина Україна", ЄУ'),
        (['ПРОГРАМА'], '"Програма", П'),
        (['  багато   пробілів '], '"Багато Пробілів", БП'),
        (['hello world'], '"Hello World", HW'),
        ([''], 'порожній рядок'),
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

"""Задача 3.3. Цифри трицифрового числа та їхня сума.

Запуск програми:  python 3.3.py
Запуск тестів:    python 3.3.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    d1 = n // 100
    d2 = n // 10 % 10
    d3 = n % 10
    print(f"{d1} {d2} {d3}, сума = {d1 + d2 + d3}")


class Test(unittest.TestCase):
    CASES = [
        ('473', '4 7 3, сума = 14'),
        ('100', '1 0 0, сума = 1'),
        ('999', '9 9 9, сума = 27'),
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

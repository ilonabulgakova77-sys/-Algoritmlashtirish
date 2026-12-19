"""Задача 6.6. Просте чи складене число (дільники до кореня).

Запуск програми:  python 6.6.py
Запуск тестів:    python 6.6.py test
"""
import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


def main():
    n = int(input())
    if n < 1:
        print("помилка")
    elif n == 1:
        print("ні просте, ні складене")
    else:
        d = 2
        prime = True
        while d * d <= n and prime:
            if n % d == 0:
                prime = False
            d += 1
        if prime:
            print("просте")
        else:
            print("складене")


class Test(unittest.TestCase):
    CASES = [
        ('21', 'складене'),
        ('29', 'просте'),
        ('1', 'ні просте, ні складене'),
        ('2', 'просте'),
        ('3', 'просте'),
        ('4', 'складене'),
        ('9', 'складене'),
        ('49', 'складене'),
        ('97', 'просте'),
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

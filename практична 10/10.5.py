"""Задача 10.5. gcd(a, b): НСД за алгоритмом Евкліда.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.5.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""
import math


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def gcd_iter(a, b):
    """Обчислює НСД ітеративно (алгоритм Евкліда з остачею).

    Параметри:
        a (int): перше ціле число.
        b (int): друге ціле число.

    Повертає:
        int: невід'ємний НСД(a, b); gcd(0, 0) = 0.
    """
    while b != 0:
        a, b = b, a % b
    return abs(a)


def gcd_rec(a, b):
    """Обчислює НСД рекурсивно: gcd(a, b) = gcd(b, a % b), gcd(a, 0) = |a|.

    Параметри:
        a (int): перше ціле число.
        b (int): друге ціле число.

    Повертає:
        int: невід'ємний НСД(a, b); gcd(0, 0) = 0.
    """
    if b == 0:
        return abs(a)
    return gcd_rec(b, a % b)


def run_tests():
    for f in (gcd_iter, gcd_rec):
        assert f(48, 18) == 6
        assert f(17, 5) == 1
        assert f(12, 0) == 12
        assert f(0, 5) == 5
        assert f(0, 0) == 0
        assert f(100, 75) == 25
        assert f(7, 7) == 7
        assert f(-12, 18) == 6
    # перевірка збігу варіантів (math.gcd використано лише в тесті)
    for a in range(0, 60):
        for b in range(0, 60):
            assert gcd_iter(a, b) == gcd_rec(a, b) == math.gcd(a, b)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

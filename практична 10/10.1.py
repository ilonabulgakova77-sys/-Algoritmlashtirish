"""Задача 10.1. factorial(n): факторіал.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.1.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def factorial_iter(n):
    """Обчислює n! ітеративно (циклом).

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: значення n!.

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_rec(n):
    """Обчислює n! рекурсивно: n! = n * (n - 1)!, 0! = 1.

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: значення n!.

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n <= 1:
        return 1
    return n * factorial_rec(n - 1)


def run_tests():
    for f in (factorial_iter, factorial_rec):
        assert f(0) == 1
        assert f(1) == 1
        assert f(5) == 120
        assert f(10) == 3628800
        assert f(20) == 2432902008176640000
        assert raises_value_error(f, -1)
    for n in range(0, 30):
        assert factorial_iter(n) == factorial_rec(n)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

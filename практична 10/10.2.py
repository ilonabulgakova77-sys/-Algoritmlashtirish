"""Задача 10.2. digit_sum(n): сума цифр.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.2.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def digit_sum_iter(n):
    """Обчислює суму цифр числа ітеративно.

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: сума десяткових цифр n (для 0 - нуль).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def digit_sum_rec(n):
    """Обчислює суму цифр числа рекурсивно: остання цифра + сума решти.

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: сума десяткових цифр n.

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n < 10:
        return n
    return n % 10 + digit_sum_rec(n // 10)


def run_tests():
    for f in (digit_sum_iter, digit_sum_rec):
        assert f(0) == 0
        assert f(7) == 7
        assert f(12345) == 15
        assert f(999) == 27
        assert f(100) == 1
        assert f(9876543210) == 45
        assert raises_value_error(f, -5)
    for n in range(0, 3000):
        assert digit_sum_iter(n) == digit_sum_rec(n)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

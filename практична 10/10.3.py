"""Задача 10.3. digit_count(n): кількість цифр.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.3.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def digit_count_iter(n):
    """Обчислює кількість цифр числа ітеративно.

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: кількість десяткових цифр n (для 0 - одна цифра).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    count = 1
    while n >= 10:
        n //= 10
        count += 1
    return count


def digit_count_rec(n):
    """Обчислює кількість цифр числа рекурсивно: 1 + кількість цифр у n // 10.

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: кількість десяткових цифр n (для 0 - одна цифра).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n < 10:
        return 1
    return 1 + digit_count_rec(n // 10)


def run_tests():
    for f in (digit_count_iter, digit_count_rec):
        assert f(0) == 1
        assert f(7) == 1
        assert f(70500) == 5
        assert f(9) == 1
        assert f(10) == 2
        assert f(99) == 2
        assert f(100) == 3
        assert f(1000000000) == 10
        assert raises_value_error(f, -1)
    for n in range(0, 3000):
        assert digit_count_iter(n) == digit_count_rec(n)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

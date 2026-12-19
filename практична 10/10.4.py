"""Задача 10.4. power(a, n): степінь без оператора **.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.4.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def power_iter(a, n):
    """Обчислює a^n ітеративно (швидке піднесення: подвоєння основи), без **.

    Параметри:
        a (int | float): основа.
        n (int): показник степеня, n >= 0.

    Повертає:
        int | float: значення a^n (0^0 за домовленістю дорівнює 1).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    result = 1
    base = a
    while n > 0:
        if n % 2 == 1:
            result *= base
        base *= base
        n //= 2
    return result


def power_rec(a, n):
    """Обчислює a^n рекурсивно за O(log n) множень, без **.

    a^n = (a^(n//2))^2 при парному n і (a^(n//2))^2 * a при непарному.

    Параметри:
        a (int | float): основа.
        n (int): показник степеня, n >= 0.

    Повертає:
        int | float: значення a^n (0^0 за домовленістю дорівнює 1).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n == 0:
        return 1
    half = power_rec(a, n // 2)
    if n % 2 == 0:
        return half * half
    return half * half * a


def run_tests():
    for f in (power_iter, power_rec):
        assert f(2, 10) == 1024
        assert f(5, 0) == 1
        assert f(3, 4) == 81
        assert f(0, 0) == 1
        assert f(0, 5) == 0
        assert f(-2, 3) == -8
        assert f(-2, 4) == 16
        assert f(1.5, 2) == 2.25
        assert f(2, 100) == 1267650600228229401496703205376
        assert raises_value_error(f, 2, -1)
    # перевірка збігу варіантів (оператор ** використано лише в тесті)
    for a in range(-4, 5):
        for n in range(0, 20):
            assert power_iter(a, n) == power_rec(a, n) == a ** n


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

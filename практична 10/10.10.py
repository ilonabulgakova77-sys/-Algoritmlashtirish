"""Задача 10.10. binary(n): двійкове подання без bin().

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.10.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def binary_iter(n):
    """Перетворює число на рядок двійкових цифр ітеративно (ділення на 2).

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        str: двійкове подання без префікса "0b" (для 0 - рядок "0").

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n == 0:
        return "0"
    result = ""
    while n > 0:
        result = str(n % 2) + result
        n //= 2
    return result


def binary_rec(n):
    """Перетворює число на рядок двійкових цифр рекурсивно.

    binary(n) = binary(n // 2) + остання двійкова цифра (n % 2).

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        str: двійкове подання без префікса "0b" (для 0 - рядок "0").

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n < 2:
        return str(n)
    return binary_rec(n // 2) + str(n % 2)


def run_tests():
    for f in (binary_iter, binary_rec):
        assert f(0) == "0"
        assert f(1) == "1"
        assert f(10) == "1010"
        assert f(255) == "11111111"
        assert f(2) == "10"
        assert f(1024) == "10000000000"
        assert raises_value_error(f, -1)
    # перевірка збігу варіантів (bin() використано лише в тесті)
    for n in range(0, 1000):
        assert binary_iter(n) == binary_rec(n) == bin(n)[2:]


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

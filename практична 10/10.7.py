"""Задача 10.7. reverse_number(n): число навпаки.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.7.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def reverse_number_iter(n):
    """Повертає число, записане цифрами n у зворотному порядку (ітеративно).

    Параметри:
        n (int): ціле число, n >= 0.

    Повертає:
        int: число навпаки; кінцеві нулі n зникають (1200 -> 21).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return rev


def reverse_number_rec(n, acc=0):
    """Повертає число навпаки рекурсивно з накопичувачем acc.

    На кожному кроці остання цифра n дописується праворуч до acc.

    Параметри:
        n (int): ціле число, n >= 0.
        acc (int): службовий накопичувач; у виклику ззовні не передається.

    Повертає:
        int: число навпаки; кінцеві нулі n зникають (1200 -> 21).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n == 0:
        return acc
    return reverse_number_rec(n // 10, acc * 10 + n % 10)


def run_tests():
    for f in (reverse_number_iter, reverse_number_rec):
        assert f(12345) == 54321
        assert f(7) == 7
        assert f(1200) == 21
        assert f(0) == 0
        assert f(100) == 1
        assert f(121) == 121
        assert f(1000000) == 1
        assert raises_value_error(f, -12)
    for n in range(0, 3000):
        assert reverse_number_iter(n) == reverse_number_rec(n)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

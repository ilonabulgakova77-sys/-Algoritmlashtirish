"""Задача 10.6. fib(n): число Фібоначчі, мемоізація і порівняння часу.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.6.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""
import time


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def fib_iter(n):
    """Обчислює n-те число Фібоначчі ітеративно (fib(0)=0, fib(1)=1).

    Параметри:
        n (int): номер числа, n >= 0.

    Повертає:
        int: fib(n).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_naive(n):
    """Наївна рекурсія fib(n) = fib(n-1) + fib(n-2) (експоненційний час!).

    Параметри:
        n (int): номер числа, n >= 0.

    Повертає:
        int: fib(n).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_rec(n, memo=None):
    """Рекурсивне fib(n) з мемоізацією: кожне значення обчислюється один раз.

    Параметри:
        n (int): номер числа, n >= 0 (глибина рекурсії ~ n, тому n < ~900).
        memo (dict | None): службовий словник уже обчислених значень;
            у виклику ззовні не передається.

    Повертає:
        int: fib(n).

    Виняток:
        ValueError: якщо n < 0.
    """
    if n < 0:
        raise ValueError("n має бути >= 0")
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_rec(n - 1, memo) + fib_rec(n - 2, memo)
    return memo[n]


def run_tests():
    for f in (fib_iter, fib_rec, fib_naive):
        assert f(0) == 0
        assert f(1) == 1
        assert f(10) == 55
        assert f(15) == 610
        assert f(20) == 6765
        assert raises_value_error(f, -1)
    assert fib_iter(30) == fib_rec(30) == 832040
    assert fib_iter(50) == fib_rec(50) == 12586269025
    for n in range(0, 101):
        assert fib_iter(n) == fib_rec(n)
    for n in range(0, 21):
        assert fib_iter(n) == fib_naive(n)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

    n = 35
    start = time.perf_counter()
    r1 = fib_naive(n)
    t1 = time.perf_counter() - start
    start = time.perf_counter()
    r2 = fib_rec(n)
    t2 = time.perf_counter() - start
    assert r1 == r2 == fib_iter(n) == 9227465
    print(f"fib({n}) наївно:     {r1}, {t1:.3f} с")
    print(f"fib({n}) мемоізація: {r2}, {t2:.6f} с")
    print(f"мемоізація швидша приблизно в {t1 / max(t2, 1e-9):,.0f} разів")

"""Задача 15.6: n-те число Фібоначчі."""
import time
from functools import lru_cache

def naive(n):
    if n <= 1:
        return n
    return naive(n - 1) + naive(n - 2)

def optimized(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def benchmark():
    print("n | рекурсія без кешу, с | ітерація, с")
    for n in (25, 30, 32):
        times = []
        for fn in (naive, optimized):
            t0 = time.perf_counter()
            fn(n)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(φⁿ) (часто грубо оцінюють O(2ⁿ)); ітерація O(n).")
    print("Пам'ять: naive O(n) через стек рекурсії; ітерація O(1).")
    benchmark()

"""Задача 15.10: перевірка простоти та решето Ератосфена."""
import time
import math

def is_prime_naive(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

def is_prime_sqrt(n):
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True

def sieve(n):
    if n < 2:
        return []
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    for p in range(2, math.isqrt(n) + 1):
        if prime[p]:
            for multiple in range(p*p, n + 1, p):
                prime[multiple] = False
    return [i for i, flag in enumerate(prime) if flag]

def benchmark():
    print("n | перевірка до n, с | до sqrt(n), с | решето до n, с")
    for n in (1000, 2000, 4000):
        candidate = n - 1  # непарне число; для частини значень перевірка може завершитися рано
        times = []
        for fn, arg in ((is_prime_naive, candidate), (is_prime_sqrt, candidate), (sieve, n)):
            t0 = time.perf_counter()
            fn(arg)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f} | {times[2]:.6f}")

if __name__ == "__main__":
    print("Перевірка: naive O(n), до sqrt O(√n); пам'ять O(1) для обох.")
    print("Решето: O(n log log n) часу та O(n) пам'яті.")
    benchmark()

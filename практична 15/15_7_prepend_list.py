"""Задача 15.7: створення списку додаванням на початок."""
import time
from collections import deque

def naive(n):
    result = []
    for x in range(n):
        result.insert(0, x)
    return result

def append_reverse(n):
    result = []
    for x in range(n):
        result.append(x)
    result.reverse()
    return result

def deque_method(n):
    result = deque()
    for x in range(n):
        result.appendleft(x)
    return result

def benchmark():
    print("n | insert(0), с | append+reverse, с | deque, с")
    for n in (1000, 2000, 4000):
        times = []
        for fn in (naive, append_reverse, deque_method):
            t0 = time.perf_counter()
            fn(n)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f} | {times[2]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(n²); append+reverse O(n); deque O(n).")
    print("Пам'ять: усі O(n).")
    benchmark()

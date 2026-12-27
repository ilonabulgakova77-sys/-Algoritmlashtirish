"""Задача 15.2: спільні елементи двох списків."""
import time

def naive(a, b):
    return list(dict.fromkeys(x for x in a if x in b))

def optimized(a, b):
    b_set = set(b)
    return list(dict.fromkeys(x for x in a if x in b_set))

def benchmark():
    print("n (=m) | наївно, с | set, с")
    for n in (1000, 2000, 4000):
        a = list(range(n))
        b = list(range(n, 2*n))  # немає збігів — повністю перевіряється a
        times = []
        for fn in (naive, optimized):
            t0 = time.perf_counter()
            fn(a, b)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(n·m), optimized O(n+m) у середньому.")
    print("Пам'ять: naive O(r) для результату; optimized O(m+r), де r — кількість результатів.")
    benchmark()

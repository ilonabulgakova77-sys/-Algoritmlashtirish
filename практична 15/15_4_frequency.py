"""Задача 15.4: підрахунок частот елементів."""
import time

def naive(data):
    return {x: data.count(x) for x in set(data)}

def optimized(data):
    freq = {}
    for x in data:
        freq[x] = freq.get(x, 0) + 1
    return freq

def benchmark():
    print("n | count(), с | словник, с")
    for n in (1000, 2000, 4000):
        data = [i % 100 for i in range(n)]
        times = []
        for fn in (naive, optimized):
            t0 = time.perf_counter()
            fn(data)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(n²), словник O(n) у середньому.")
    print("Пам'ять: naive O(u), optimized O(u), де u — кількість різних елементів.")
    benchmark()

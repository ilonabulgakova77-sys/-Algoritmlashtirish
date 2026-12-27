"""Задача 15.8: знайти пару чисел із заданою сумою."""
import time

def naive(data, target):
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] + data[j] == target:
                return data[i], data[j]
    return None

def optimized(data, target):
    seen = set()
    for x in data:
        y = target - x
        if y in seen:
            return y, x
        seen.add(x)
    return None

def benchmark():
    print("n | два цикли, с | set, с")
    for n in (1000, 2000, 4000):
        data = list(range(n))
        target = 2*n + 1  # пари немає: найгірший випадок
        times = []
        for fn in (naive, optimized):
            t0 = time.perf_counter()
            fn(data, target)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(n²), set O(n) у середньому.")
    print("Пам'ять: naive O(1), optimized O(n).")
    benchmark()

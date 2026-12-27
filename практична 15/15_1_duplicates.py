"""Задача 15.1: перевірка повторів у списку."""
import time

def naive(data):
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] == data[j]:
                return True
    return False

def optimized(data):
    seen = set()
    for x in data:
        if x in seen:
            return True
        seen.add(x)
    return False

def benchmark():
    print("n | наївно, с | set, с")
    for n in (1000, 2000, 4000):
        data = list(range(n))  # найгірший випадок для наївного пошуку: повторів немає
        row = []
        for fn in (naive, optimized):
            t0 = time.perf_counter()
            fn(data)
            row.append(time.perf_counter() - t0)
        print(f"{n} | {row[0]:.6f} | {row[1]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(n²), optimized O(n). Пам'ять: naive O(1), optimized O(n).")
    benchmark()

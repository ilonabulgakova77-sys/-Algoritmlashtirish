"""Задача 15.3: побудова рядка. keep навмисно вимикає оптимізацію CPython."""
import time

def naive(n, ch="x"):
    s = ""
    for _ in range(n):
        keep = s       # додаткове посилання на попередній рядок
        s = keep + ch  # копіювання попереднього вмісту
    return s

def optimized(n, ch="x"):
    parts = [ch] * n
    return "".join(parts)

def benchmark():
    print("n | s += з keep, с | join, с")
    for n in (1000, 2000, 4000):
        times = []
        for fn in (naive, optimized):
            t0 = time.perf_counter()
            fn(n)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f}")

if __name__ == "__main__":
    print("Час: naive O(n²), join O(n). Пам'ять: обидва O(n); naive створює багато тимчасових рядків.")
    benchmark()

"""Задача 15.5: 1000 пошукових запитів у масиві."""
import time
from bisect import bisect_left

Q = 1000

def naive(data, queries):
    return [x in data for x in queries]

def sorted_search(data, queries):
    arr = sorted(data)
    result = []
    for x in queries:
        i = bisect_left(arr, x)
        result.append(i < len(arr) and arr[i] == x)
    return result

def set_search(data, queries):
    values = set(data)
    return [x in values for x in queries]

def benchmark():
    print("n | лінійний, с | sort+binary, с | set, с")
    for n in (1000, 2000, 4000):
        data = list(range(n))
        queries = [n + i for i in range(Q)]  # невдалі запити змушують сканувати весь список
        times = []
        for fn in (naive, sorted_search, set_search):
            t0 = time.perf_counter()
            fn(data, queries)
            times.append(time.perf_counter() - t0)
        print(f"{n} | {times[0]:.6f} | {times[1]:.6f} | {times[2]:.6f}")

if __name__ == "__main__":
    print(f"q={Q}. Час: naive O(qn); sort+binary O(n log n + q log n); set O(n+q) у середньому.")
    print("Пам'ять: naive O(q), sort+binary O(n+q), set O(n+q).")
    benchmark()

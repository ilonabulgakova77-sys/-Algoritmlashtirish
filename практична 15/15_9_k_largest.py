"""Задача 15.9: k найбільших елементів."""
import time
import heapq

def naive(data, k):
    work = list(data)
    result = []
    for _ in range(min(k, len(work))):
        x = max(work)
        result.append(x)
        work.remove(x)
    return result

def sorted_all(data, k):
    return sorted(data, reverse=True)[:k]

def heap_method(data, k):
    return heapq.nlargest(k, data)

def benchmark():
    print("n, k | повторний max, с | sort, с | nlargest, с")
    for n in (1000, 2000, 4000):
        k = 1000
        data = [((i * 7919) % (n * 3)) for i in range(n)]
        times = []
        for fn in (naive, sorted_all, heap_method):
            t0 = time.perf_counter()
            fn(data, k)
            times.append(time.perf_counter() - t0)
        print(f"{n}, {k} | {times[0]:.6f} | {times[1]:.6f} | {times[2]:.6f}")

if __name__ == "__main__":
    print("Для k≤n: naive O(kn), sort O(n log n), heapq.nlargest O(n log k).")
    print("Пам'ять: naive O(n+k), sort O(n), heap O(k) додатково (не враховуючи вхід).")
    print("Використано k=1000, щоб було помітніше порівняння.")
    benchmark()

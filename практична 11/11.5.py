"""Задача 11.5. Швидке сортування (quicksort) і гірший випадок для pivot.

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.5.py  (виконує assert-тести й показує результати)
"""

# Тестові набори з умови задачі
SETS = {
    "A": [5, 2, 9, 1, 5, 6],  # звичайний, з повтором
    "B": [1, 2, 3, 4, 5],     # уже відсортований
    "C": [5, 4, 3, 2, 1],     # зворотний порядок
    "D": [],                  # порожній
    "E": [7],                 # один елемент
}
EXPECTED = {
    "A": [1, 2, 5, 5, 6, 9],
    "B": [1, 2, 3, 4, 5],
    "C": [1, 2, 3, 4, 5],
    "D": [],
    "E": [7],
}


def _swap(a, i, j, stats):
    """Міняє місцями a[i] і a[j], якщо це різні позиції, і рахує обмін."""
    if i != j:
        a[i], a[j] = a[j], a[i]
        stats["swaps"] += 1


def _median_index(a, lo, mid, hi, stats):
    """Повертає індекс медіани з трьох елементів a[lo], a[mid], a[hi] (з підрахунком порівнянь)."""
    stats["comparisons"] += 1
    if a[lo] <= a[mid]:
        stats["comparisons"] += 1
        if a[mid] <= a[hi]:
            return mid
        stats["comparisons"] += 1
        if a[lo] <= a[hi]:
            return hi
        return lo
    stats["comparisons"] += 1
    if a[lo] <= a[hi]:
        return lo
    stats["comparisons"] += 1
    if a[mid] <= a[hi]:
        return hi
    return mid


def _quick_rec(a, lo, hi, depth, stats, pivot):
    """Рекурсивна частина швидкого сортування для відрізка a[lo..hi]."""
    if depth > stats["max_depth"]:
        stats["max_depth"] = depth
    if lo >= hi:
        return
    if pivot == "median3":
        m = _median_index(a, lo, (lo + hi) // 2, hi, stats)
        _swap(a, m, hi, stats)
    p = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        stats["comparisons"] += 1
        if a[j] <= p:
            i += 1
            _swap(a, i, j, stats)
    _swap(a, i + 1, hi, stats)
    _quick_rec(a, lo, i, depth + 1, stats, pivot)
    _quick_rec(a, i + 2, hi, depth + 1, stats, pivot)


def quick_sort(a, pivot="last"):
    """Сортує список за зростанням швидким сортуванням (на місці, розбиття Ломуто).

    Параметри:
        a (list): список порівнюваних елементів; змінюється на місці.
        pivot (str): стратегія вибору опорного елемента:
            "last"    - останній елемент відрізка (на відсортованих даних дає гірший випадок);
            "median3" - медіана з першого, середнього й останнього елементів.

    Повертає:
        tuple[int, int, int]: (порівнянь, обмінів, максимальна глибина рекурсії).
    """
    stats = {"comparisons": 0, "swaps": 0, "max_depth": 0}
    _quick_rec(a, 0, len(a) - 1, 1, stats, pivot)
    return stats["comparisons"], stats["swaps"], stats["max_depth"]


def run_tests():
    for name, original in SETS.items():
        for strategy in ("last", "median3"):
            a = original[:]
            quick_sort(a, strategy)
            assert a == EXPECTED[name], (name, strategy)
    # точні лічильники для pivot = останній елемент
    assert quick_sort(SETS["B"][:]) == (10, 0, 5)
    assert quick_sort(SETS["C"][:]) == (10, 2, 5)
    assert quick_sort([]) == (0, 0, 1)
    assert quick_sort([7]) == (0, 0, 1)
    # гірший випадок: відсортований список і pivot = останній елемент
    n = 300
    data = list(range(n))
    comparisons, _, depth = quick_sort(data[:], "last")
    assert comparisons == n * (n - 1) // 2 and depth == n
    # медіана трьох на тих самих даних - глибина і порівняння різко менші
    comparisons2, _, depth2 = quick_sort(data[:], "median3")
    assert depth2 < 20 and comparisons2 < comparisons // 5


if __name__ == "__main__":
    run_tests()

    print("Швидке сортування (pivot = останній елемент)")
    for name, original in SETS.items():
        a = original[:]
        comparisons, swaps, depth = quick_sort(a)
        print(f"{name}: {original} -> {a}  порівнянь {comparisons}, обмінів {swaps}, глибина {depth}")
    print()
    n = 300
    data = list(range(n))
    c1, _, d1 = quick_sort(data[:], "last")
    c2, _, d2 = quick_sort(data[:], "median3")
    print(f"Гірший випадок - уже відсортований список із {n} елементів (як набір B):")
    print(f"  pivot = останній:   порівнянь {c1}, глибина {d1}   (n(n-1)/2 і n - квадратична поведінка)")
    print(f"  pivot = медіана 3:  порівнянь {c2}, глибина {d2}")
    print("Причина: останній елемент відсортованого списку - його максимум, тому розбиття")
    print("відділяє лише 1 елемент, а решта n-1 знову йде в рекурсію. Так само погано на наборі C.")

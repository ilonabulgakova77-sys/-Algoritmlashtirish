"""Задача 11.10. Порівняння часу роботи сортувань на 2000 випадкових елементах.

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.10.py  (виконує assert-тести й показує результати)
"""
import random
import time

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


def selection_sort(a):
    """Сортує список за зростанням методом вибору (на місці).

    На кожному кроці i шукається найменший елемент серед a[i:] і ставиться на позицію i.
    Порівнянням вважається кожна перевірка a[j] < a[min_idx]; обміном - кожна реальна
    заміна двох різних позицій.

    Параметри:
        a (list): список порівнюваних елементів; змінюється на місці.

    Повертає:
        tuple[int, int]: (кількість порівнянь, кількість обмінів).
    """
    comparisons = 0
    swaps = 0
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
    return comparisons, swaps


def insertion_sort(a):
    """Сортує список за зростанням методом вставок (на місці).

    Елемент a[i] "занурюється" ліворуч обмінами із сусідом, поки лівий сусід більший.
    Кількість обмінів дорівнює кількості інверсій у вхідному списку.

    Параметри:
        a (list): список порівнюваних елементів; змінюється на місці.

    Повертає:
        tuple[int, int]: (кількість порівнянь, кількість обмінів).
    """
    comparisons = 0
    swaps = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            comparisons += 1
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                swaps += 1
                j -= 1
            else:
                break
    return comparisons, swaps


def bubble_sort(a):
    """Сортує список за зростанням бульбашкою з ранньою зупинкою (на місці).

    Якщо під час проходу не було жодного обміну, список уже відсортований і цикл
    завершується достроково.

    Параметри:
        a (list): список порівнюваних елементів; змінюється на місці.

    Повертає:
        tuple[int, int, int]: (порівнянь, обмінів, виконаних проходів).
    """
    comparisons = 0
    swaps = 0
    passes = 0
    n = len(a)
    for p in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - p):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return comparisons, swaps, passes


def merge(left, right, stats):
    """Зливає два відсортовані списки в один відсортований (стабільно).

    Параметри:
        left (list): відсортований список.
        right (list): відсортований список.
        stats (dict): лічильники; збільшується stats["comparisons"].

    Повертає:
        list: новий відсортований список з усіх елементів left і right.
    """
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        stats["comparisons"] += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


def merge_sort_rec(a, depth, stats):
    """Рекурсивна частина сортування злиттям.

    Параметри:
        a (list): список для сортування (не змінюється).
        depth (int): поточна глибина рекурсії (кореневий виклик має глибину 1).
        stats (dict): лічильники "comparisons" і "max_depth".

    Повертає:
        list: новий відсортований список.
    """
    if depth > stats["max_depth"]:
        stats["max_depth"] = depth
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort_rec(a[:mid], depth + 1, stats)
    right = merge_sort_rec(a[mid:], depth + 1, stats)
    return merge(left, right, stats)


def merge_sort(a):
    """Сортує список за зростанням злиттям (рекурсивно); вхідний список не змінюється.

    Параметри:
        a (list): список порівнюваних елементів.

    Повертає:
        tuple[list, int, int]: (новий відсортований список, кількість порівнянь,
            максимальна глибина рекурсії; кореневий виклик має глибину 1).
    """
    stats = {"comparisons": 0, "max_depth": 0}
    result = merge_sort_rec(a, 1, stats)
    return result, stats["comparisons"], stats["max_depth"]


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


N = 2000

ALGORITHMS = [
    ("вибором", lambda a: selection_sort(a)),
    ("вставками", lambda a: insertion_sort(a)),
    ("бульбашкою", lambda a: bubble_sort(a)),
    ("злиттям", lambda a: merge_sort(a)),
    ("швидке", lambda a: quick_sort(a)),
    ("sorted()", lambda a: sorted(a)),
]


def measure(data):
    """Вимірює час кожного алгоритму на копії data та перевіряє правильність результату.

    Параметри:
        data (list[int]): список для сортування (не змінюється).

    Повертає:
        list[tuple[str, float]]: пари (назва алгоритму, час у секундах).
    """
    expected = sorted(data)
    results = []
    for name, run in ALGORITHMS:
        a = data[:]
        start = time.perf_counter()
        out = run(a)
        elapsed = time.perf_counter() - start
        # sorted() і merge_sort повертають результат, решта сортує на місці
        if name == "sorted()":
            assert out == expected
        elif name == "злиттям":
            assert out[0] == expected
        else:
            assert a == expected, name
        results.append((name, elapsed))
    return results


def run_tests():
    # правильність усіх сортувань на наборах A-E
    for name, original in SETS.items():
        for sort in (selection_sort, insertion_sort, bubble_sort, quick_sort):
            a = original[:]
            sort(a)
            assert a == EXPECTED[name], (sort.__name__, name)
        assert merge_sort(original)[0] == EXPECTED[name]
    # правильність на випадкових і "поганих" даних
    random.seed(1)
    for _ in range(50):
        data = [random.randint(-20, 20) for _ in range(random.randint(0, 30))]
        for sort in (selection_sort, insertion_sort, bubble_sort, quick_sort):
            a = data[:]
            sort(a)
            assert a == sorted(data)
        assert merge_sort(data)[0] == sorted(data)


if __name__ == "__main__":
    run_tests()

    random.seed(2024)
    data = [random.randint(0, 100000) for _ in range(N)]
    results = measure(data)
    best = min(t for _, t in results)
    print(f"Випадковий список із {N} елементів (час залежить від комп'ютера):")
    print()
    print(f"{'алгоритм':<14}{'час, с':>10}{'у скільки разів повільніше за найшвидший':>44}")
    print("-" * 68)
    for name, elapsed in results:
        print(f"{name:<14}{elapsed:>10.4f}{elapsed / best:>44,.1f}")
    # вбудований sorted() має бути швидшим за всі власні реалізації
    own = [t for name, t in results if name != "sorted()"]
    sorted_time = [t for name, t in results if name == "sorted()"][0]
    assert sorted_time < min(own)

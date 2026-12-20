"""Задача 11.8. Двійковий пошук (ітеративно).

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.8.py  (виконує assert-тести й показує результати)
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


def binary_search_iter(a, x):
    """Двійковий пошук x у відсортованому за зростанням списку (ітеративно).

    Параметри:
        a (list): список, відсортований за зростанням.
        x: шуканий елемент.

    Повертає:
        tuple[int, list[int]]: (індекс будь-якого входження x або -1,
            послідовність перевірених індексів mid).
    """
    lo = 0
    hi = len(a) - 1
    mids = []
    while lo <= hi:
        mid = (lo + hi) // 2
        mids.append(mid)
        if a[mid] == x:
            return mid, mids
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, mids


def run_tests():
    a = [1, 3, 5, 7, 9, 11]
    assert binary_search_iter(a, 9) == (4, [2, 4])      # приклад з умови
    assert binary_search_iter(a, 1) == (0, [2, 0])
    assert binary_search_iter(a, 11) == (5, [2, 4, 5])
    assert binary_search_iter(a, 4) == (-1, [2, 0, 1])  # відсутнє значення
    assert binary_search_iter(a, 100) == (-1, [2, 4, 5])
    assert binary_search_iter(a, -3) == (-1, [2, 0])
    assert binary_search_iter([], 3) == (-1, [])
    assert binary_search_iter([7], 7) == (0, [0])
    assert binary_search_iter([7], 8) == (-1, [0])
    assert binary_search_iter(SETS["B"], 5) == (4, [2, 3, 4])
    # кожен елемент знаходиться за не більше ніж log2(n)+1 перевірок
    big = list(range(0, 1000, 3))
    for i in range(len(big)):
        index, mids = binary_search_iter(big, big[i])
        assert index == i and len(mids) <= 10


if __name__ == "__main__":
    run_tests()

    print("Двійковий пошук (ітеративно)")
    a = [1, 3, 5, 7, 9, 11]
    for x in (9, 1, 11, 4, 100):
        index, mids = binary_search_iter(a, x)
        mids_text = ", ".join(str(m) for m in mids)
        print(f"{a}, шукаємо {x}: mid: {mids_text if mids_text else '-'} -> індекс {index}")

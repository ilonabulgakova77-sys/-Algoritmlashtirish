"""Задача 11.9. Двійковий пошук (рекурсивно) і порівняння з ітеративним.

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.9.py  (виконує assert-тести й показує результати)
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


def binary_search_rec(a, x, lo=0, hi=None):
    """Двійковий пошук x у відсортованому за зростанням списку (рекурсивно).

    Параметри:
        a (list): список, відсортований за зростанням.
        x: шуканий елемент.
        lo (int): ліва межа пошуку (службовий параметр).
        hi (int | None): права межа пошуку; None - кінець списку (службовий параметр).

    Повертає:
        int: індекс будь-якого входження x або -1 (глибина рекурсії ~ log2(n)).
    """
    if hi is None:
        hi = len(a) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if a[mid] == x:
        return mid
    if a[mid] < x:
        return binary_search_rec(a, x, mid + 1, hi)
    return binary_search_rec(a, x, lo, mid - 1)


def run_tests():
    a = [1, 3, 5, 7, 9, 11]
    assert binary_search_rec(a, 9) == 4
    assert binary_search_rec(a, 1) == 0
    assert binary_search_rec(a, 11) == 5
    assert binary_search_rec(a, 4) == -1
    assert binary_search_rec([], 3) == -1
    assert binary_search_rec([7], 7) == 0
    assert compare_all() > 0


def compare_all():
    """Порівнює рекурсивний і ітеративний пошук на всіх елементах і на відсутніх значеннях.

    Повертає:
        int: кількість виконаних порівнянь результатів (розбіжність викликає AssertionError).
    """
    arrays = [
        SETS["D"],
        SETS["E"],
        EXPECTED["A"],             # відсортований A, з повтором 5
        EXPECTED["B"],
        [1, 3, 5, 7, 9, 11],
        list(range(0, 200, 3)),
        [2, 2, 2, 2],              # усі однакові
    ]
    checked = 0
    for arr in arrays:
        # присутні значення
        for i in range(len(arr)):
            assert binary_search_rec(arr, arr[i]) == binary_search_iter(arr, arr[i])[0]
            checked += 1
        # відсутні значення, зокрема менші за мінімум і більші за максимум
        for x in range(-5, 210):
            assert binary_search_rec(arr, x) == binary_search_iter(arr, x)[0]
            checked += 1
    return checked


if __name__ == "__main__":
    run_tests()

    checked = compare_all()
    print("Двійковий пошук: рекурсивний варіант проти ітеративного")
    print(f"Виконано {checked} порівнянь результатів - розбіжностей немає.")

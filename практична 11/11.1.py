"""Задача 11.1. Сортування вибором.

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.1.py  (виконує assert-тести й показує результати)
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


def run_tests():
    expected_stats = {"A": (15, 4), "B": (10, 0), "C": (10, 2), "D": (0, 0), "E": (0, 0)}
    for name, original in SETS.items():
        a = original[:]
        assert selection_sort(a) == expected_stats[name], name
        assert a == EXPECTED[name], name
    # кількість порівнянь не залежить від даних: n(n-1)/2
    for n in range(0, 30):
        a = list(range(n, 0, -1))
        assert selection_sort(a)[0] == n * (n - 1) // 2


if __name__ == "__main__":
    run_tests()

    print("Сортування вибором")
    for name, original in SETS.items():
        a = original[:]
        comparisons, swaps = selection_sort(a)
        print(f"{name}: {original} -> {a}  порівнянь {comparisons}, обмінів {swaps}")

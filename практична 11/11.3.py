"""Задача 11.3. Сортування бульбашкою з ранньою зупинкою.

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.3.py  (виконує assert-тести й показує результати)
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


def run_tests():
    expected_stats = {
        "A": (14, 6, 4),
        "B": (4, 0, 1),   # один прохід: обмінів не було - ранній вихід
        "C": (10, 10, 4),
        "D": (0, 0, 0),
        "E": (0, 0, 0),
    }
    for name, original in SETS.items():
        a = original[:]
        assert bubble_sort(a) == expected_stats[name], name
        assert a == EXPECTED[name], name
    # на відсортованому списку завжди рівно один прохід і n-1 порівнянь
    for n in range(2, 40):
        a = list(range(n))
        assert bubble_sort(a) == (n - 1, 0, 1)


if __name__ == "__main__":
    run_tests()

    print("Сортування бульбашкою з ранньою зупинкою")
    for name, original in SETS.items():
        a = original[:]
        comparisons, swaps, passes = bubble_sort(a)
        print(f"{name}: {original} -> {a}  порівнянь {comparisons}, обмінів {swaps}, проходів {passes}")
    print()
    print("Набір B: виконано лише 1 прохід - обмінів не було, тому алгоритм зупинився достроково.")

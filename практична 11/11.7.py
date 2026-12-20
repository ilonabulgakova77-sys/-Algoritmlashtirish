"""Задача 11.7. Лінійний пошук.

Алгоритми реалізовано самостійно: без sort(), sorted(), index() та оператора in для
пошуку. Функції sorted() і порівняння зі списками-еталонами використано лише в тестах.
Запуск: python 11.7.py  (виконує assert-тести й показує результати)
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


def linear_search(a, x):
    """Лінійний пошук першого входження x у списку (без in та index).

    Параметри:
        a (list): список (довільний, не обов'язково відсортований).
        x: шуканий елемент.

    Повертає:
        tuple[int, int]: (індекс першого входження або -1, кількість порівнянь).
    """
    comparisons = 0
    for i in range(len(a)):
        comparisons += 1
        if a[i] == x:
            return i, comparisons
    return -1, comparisons


def run_tests():
    a = SETS["A"]
    assert linear_search(a, 9) == (2, 3)
    assert linear_search(a, 100) == (-1, 6)
    assert linear_search(a, 5) == (0, 1)     # перше з двох входжень
    assert linear_search(a, 6) == (5, 6)     # останній елемент
    assert linear_search(SETS["D"], 1) == (-1, 0)
    assert linear_search(SETS["E"], 7) == (0, 1)
    assert linear_search(SETS["E"], 8) == (-1, 1)
    assert linear_search(SETS["B"], 1) == (0, 1)
    assert linear_search(SETS["C"], 1) == (4, 5)
    assert a == [5, 2, 9, 1, 5, 6]            # список не змінено


if __name__ == "__main__":
    run_tests()

    print("Лінійний пошук")
    for name, x in (("A", 9), ("A", 100), ("A", 5), ("B", 3), ("C", 1), ("D", 1), ("E", 7)):
        index, comparisons = linear_search(SETS[name], x)
        print(f"{name} {SETS[name]}, шукаємо {x}: індекс {index} ({comparisons} порівнянь)")

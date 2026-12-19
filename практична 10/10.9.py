"""Задача 10.9. list_sum(a): сума елементів списку без sum().

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.9.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def list_sum_iter(a):
    """Обчислює суму елементів списку ітеративно, без sum().

    Параметри:
        a (list[int | float]): список чисел (може бути порожнім).

    Повертає:
        int | float: сума елементів; для порожнього списку 0.
    """
    total = 0
    for x in a:
        total += x
    return total


def list_sum_rec(a):
    """Обчислює суму елементів списку рекурсивно: перший елемент + сума решти.

    Вхідний список не змінюється (рекурсія працює із зрізами).

    Параметри:
        a (list[int | float]): список чисел (глибина рекурсії ~ len(a)).

    Повертає:
        int | float: сума елементів; для порожнього списку 0.
    """
    if not a:
        return 0
    return a[0] + list_sum_rec(a[1:])


def run_tests():
    for f in (list_sum_iter, list_sum_rec):
        assert f([]) == 0
        assert f([5]) == 5
        assert f([1, 2, 3, 4]) == 10
        assert f([-1, 1]) == 0
        assert f([0, 0, 0]) == 0
        assert f([0.5, 0.5]) == 1.0
        assert f(list(range(1, 101))) == 5050
        data = [3, 1, 2]
        f(data)
        assert data == [3, 1, 2]  # список не змінено
    for a in ([], [1], [1, -1, 5], list(range(50))):
        assert list_sum_iter(a) == list_sum_rec(a) == sum(a)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

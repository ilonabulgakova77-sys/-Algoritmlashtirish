"""Задача 14.2. Клас Circle - коло; порівняння й сортування списку кіл.

Запуск: python 14.2.py  (виконує перевірки assert і показує демонстрацію)
"""
import math
from functools import total_ordering


def _positive(value, name):
    """Перевіряє, що value - скінченне додатне число (int або float, не bool).

    Параметри:
        value: перевіряване значення.
        name (str): назва параметра для повідомлення про помилку.

    Повертає:
        int | float: те саме значення.

    Виняток:
        ValueError: якщо value не число, не скінченне або не додатне.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} має бути числом, отримано {value!r}")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} має бути додатним скінченним числом, отримано {value!r}")
    return value


@total_ordering
class Circle:
    """Коло з радіусом r.

    Кола порівнюються за радіусом: __eq__ - однакові радіуси, __lt__ - менший радіус
    (декоратор total_ordering додає решту операцій порівняння), тому список кіл можна сортувати.
    Коло незмінне: scale() повертає нове коло.

    Атрибути:
        r (int | float): радіус (лише читання).
    """

    def __init__(self, r):
        """Створює коло.

        Параметри:
            r (int | float): радіус, r > 0.

        Виняток:
            ValueError: якщо r не є скінченним додатним числом.
        """
        self._r = _positive(r, "r")

    @property
    def r(self):
        """Радіус кола."""
        return self._r

    def area(self):
        """Повертає площу круга pi * r^2."""
        return math.pi * self._r ** 2

    def circumference(self):
        """Повертає довжину кола 2 * pi * r."""
        return 2 * math.pi * self._r

    def scale(self, k):
        """Повертає нове коло з радіусом r * k (поточне коло не змінюється).

        Параметри:
            k (int | float): коефіцієнт масштабування, k > 0.

        Виняток:
            ValueError: якщо k не є скінченним додатним числом.
        """
        return Circle(self._r * _positive(k, "k"))

    def __eq__(self, other):
        """Кола рівні, якщо їхні радіуси однакові."""
        if not isinstance(other, Circle):
            return NotImplemented
        return self._r == other._r

    def __lt__(self, other):
        """Одне коло менше за інше, якщо його радіус менший."""
        if not isinstance(other, Circle):
            return NotImplemented
        return self._r < other._r

    def __hash__(self):
        """Хеш за радіусом (узгоджений з __eq__)."""
        return hash(self._r)

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"Коло r={self._r:g} (довжина {self.circumference():.2f}, площа {self.area():.2f})"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Circle(r={self._r!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Circle за допомогою assert."""
    c = Circle(2.5)
    assert f"{c.circumference():.2f}" == "15.71" and f"{c.area():.2f}" == "19.63"
    assert math.isclose(Circle(1).area(), math.pi)
    # масштабування повертає нове коло
    big = c.scale(2)
    assert big.r == 5.0 and c.r == 2.5 and big is not c
    # порівняння та сортування
    circles = [Circle(3), Circle(1), Circle(2)]
    assert [x.r for x in sorted(circles)] == [1, 2, 3]
    assert min(circles).r == 1 and max(circles).r == 3
    assert Circle(2) == Circle(2.0) and Circle(1) != Circle(2)
    assert Circle(1) < Circle(2) and Circle(3) > Circle(2) and Circle(2) <= Circle(2)
    assert len({Circle(2), Circle(2.0)}) == 1                      # однакові радіуси - однаковий хеш
    assert (Circle(1) == 1) is False and raises(TypeError, lambda: Circle(1) < 5)
    assert repr(c) == "Circle(r=2.5)"
    for bad in (0, -1, "2", None, True):
        assert raises(ValueError, Circle, bad), bad
    assert raises(ValueError, c.scale, 0) and raises(ValueError, c.scale, -2)


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    circles = [Circle(3), Circle(1), Circle(2.5), Circle(2)]
    print("до сортування:  ", [x.r for x in circles])
    print("після сортування:", [x.r for x in sorted(circles)])
    for circle in sorted(circles, reverse=True):
        print(circle)
    print("scale(2):", Circle(1.5).scale(2), "| repr:", repr(Circle(1.5).scale(2)))

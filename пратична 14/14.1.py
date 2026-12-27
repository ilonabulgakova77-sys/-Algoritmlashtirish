"""Задача 14.1. Клас Rectangle - прямокутник.

Запуск: python 14.1.py  (виконує перевірки assert і показує демонстрацію)
"""
import math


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


class Rectangle:
    """Прямокутник зі сторонами a і b.

    Сторони - скінченні додатні числа; після створення не змінюються.

    Атрибути:
        a (int | float): перша сторона (лише читання).
        b (int | float): друга сторона (лише читання).
        diagonal (float): довжина діагоналі (лише читання).
    """

    def __init__(self, a, b):
        """Створює прямокутник.

        Параметри:
            a (int | float): перша сторона, a > 0.
            b (int | float): друга сторона, b > 0.

        Виняток:
            ValueError: якщо сторона не є скінченним додатним числом.
        """
        self._a = _positive(a, "a")
        self._b = _positive(b, "b")

    @property
    def a(self):
        """Перша сторона."""
        return self._a

    @property
    def b(self):
        """Друга сторона."""
        return self._b

    def area(self):
        """Повертає площу прямокутника a * b."""
        return self._a * self._b

    def perimeter(self):
        """Повертає периметр прямокутника 2 * (a + b)."""
        return 2 * (self._a + self._b)

    def is_square(self):
        """Повертає True, якщо прямокутник є квадратом (сторони рівні з точністю до похибки float)."""
        return math.isclose(self._a, self._b)

    @property
    def diagonal(self):
        """Довжина діагоналі sqrt(a^2 + b^2)."""
        return math.hypot(self._a, self._b)

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"Прямокутник {self._a:g}×{self._b:g} (площа {self.area():g}, периметр {self.perimeter():g})"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Rectangle(a={self._a!r}, b={self._b!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Rectangle за допомогою assert."""
    r = Rectangle(3, 4)
    assert (r.area(), r.perimeter(), r.is_square()) == (12, 14, False)
    assert r.diagonal == 5.0
    assert Rectangle(2, 2).is_square() is True
    assert Rectangle(0.1 + 0.2, 0.3).is_square() is True          # похибка float не заважає
    assert Rectangle(0.5, 100).perimeter() == 201
    assert repr(r) == "Rectangle(a=3, b=4)"
    assert str(r) == "Прямокутник 3×4 (площа 12, периметр 14)"
    for bad in ((0, 1), (1, -2), ("3", 4), (None, 1), (True, 1), (float("inf"), 1), (float("nan"), 1)):
        assert raises(ValueError, Rectangle, *bad), bad
    assert raises(AttributeError, setattr, r, "a", 10)             # сторони лише для читання


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    for rect in (Rectangle(3, 4), Rectangle(5, 5), Rectangle(1.5, 2)):
        print(rect, "| квадрат:", rect.is_square(), "| діагональ:", round(rect.diagonal, 3))
        print("  repr:", repr(rect))
    try:
        Rectangle(-1, 5)
    except ValueError as e:
        print("Rectangle(-1, 5) ->", e)

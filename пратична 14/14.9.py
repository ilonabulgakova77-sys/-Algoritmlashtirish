"""Задача 14.9. Ієрархія Shape -> Rectangle, Circle, Triangle (поліморфізм).

Запуск: python 14.9.py  (виконує перевірки assert і показує демонстрацію)
"""
import math
from abc import ABC, abstractmethod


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


class Shape(ABC):
    """Абстрактна геометрична фігура.

    Нащадки зобов'язані реалізувати area() і perimeter(); створити екземпляр Shape напряму
    неможливо. Фігури порівнюються за площею (оператор <), тому їх можна сортувати.
    """

    @abstractmethod
    def area(self):
        """Повертає площу фігури."""

    @abstractmethod
    def perimeter(self):
        """Повертає периметр фігури."""

    def describe(self):
        """Повертає рядок з описом фігури, її площею та периметром (однаковий для всіх нащадків)."""
        return f"{self}: площа {self.area():.2f}, периметр {self.perimeter():.2f}"

    def __lt__(self, other):
        """Фігура "менша", якщо її площа менша."""
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area() < other.area()


class Rectangle(Shape):
    """Прямокутник зі сторонами a і b."""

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

    def area(self):
        """Повертає площу a * b."""
        return self._a * self._b

    def perimeter(self):
        """Повертає периметр 2 * (a + b)."""
        return 2 * (self._a + self._b)

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"Прямокутник {self._a:g}×{self._b:g}"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Rectangle({self._a!r}, {self._b!r})"


class Circle(Shape):
    """Круг (коло) з радіусом r."""

    def __init__(self, r):
        """Створює коло.

        Параметри:
            r (int | float): радіус, r > 0.

        Виняток:
            ValueError: якщо r не є скінченним додатним числом.
        """
        self._r = _positive(r, "r")

    def area(self):
        """Повертає площу pi * r^2."""
        return math.pi * self._r ** 2

    def perimeter(self):
        """Повертає довжину кола 2 * pi * r."""
        return 2 * math.pi * self._r

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"Коло r={self._r:g}"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Circle({self._r!r})"


class Triangle(Shape):
    """Трикутник із трьома сторонами a, b, c."""

    def __init__(self, a, b, c):
        """Створює трикутник.

        Параметри:
            a (int | float): перша сторона, a > 0.
            b (int | float): друга сторона, b > 0.
            c (int | float): третя сторона, c > 0.

        Виняток:
            ValueError: якщо сторона некоректна або порушена строга нерівність трикутника.
        """
        self._a = _positive(a, "a")
        self._b = _positive(b, "b")
        self._c = _positive(c, "c")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError(f"сторони {a}, {b}, {c} не утворюють трикутник")

    def area(self):
        """Повертає площу за формулою Герона."""
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self._a) * (p - self._b) * (p - self._c))

    def perimeter(self):
        """Повертає периметр a + b + c."""
        return self._a + self._b + self._c

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"Трикутник {self._a:g}, {self._b:g}, {self._c:g}"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Triangle({self._a!r}, {self._b!r}, {self._c!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє ієрархію фігур за допомогою assert."""
    # значення площ і периметрів
    assert (Rectangle(3, 4).area(), Rectangle(3, 4).perimeter()) == (12, 14)
    assert math.isclose(Circle(1).area(), math.pi) and math.isclose(Circle(1).perimeter(), 2 * math.pi)
    assert (Triangle(3, 4, 5).area(), Triangle(3, 4, 5).perimeter()) == (6.0, 12)
    # абстрактний клас не можна створити; нащадок без реалізації теж
    assert raises(TypeError, Shape)

    class Incomplete(Shape):
        def area(self):
            return 0

    assert raises(TypeError, Incomplete)
    # поліморфізм: однакові виклики для різних типів
    shapes = [Rectangle(3, 4), Circle(1), Triangle(3, 4, 5), Circle(2), Rectangle(2, 2)]
    assert all(isinstance(s, Shape) for s in shapes)
    ordered = sorted(shapes)
    assert [type(s).__name__ for s in ordered] == ["Circle", "Rectangle", "Triangle", "Rectangle", "Circle"]
    areas = [s.area() for s in ordered]
    assert areas == sorted(areas)
    assert ordered[0].area() < ordered[-1].area() and (Circle(1) < Rectangle(5, 5)) is True
    assert raises(TypeError, lambda: Circle(1) < 5)
    assert Circle(1).describe() == "Коло r=1: площа 3.14, периметр 6.28"
    # некоректні дані
    for bad in ((0, 1), (-1, 2), ("3", 4)):
        assert raises(ValueError, Rectangle, *bad), bad
    for bad in (0, -1, None):
        assert raises(ValueError, Circle, bad), bad
    for bad in ((1, 2, 3), (1, 1, 5), (0, 1, 1), (-3, 4, 5), (3, 4, "5")):
        assert raises(ValueError, Triangle, *bad), bad
    assert repr(Triangle(3, 4, 5)) == "Triangle(3, 4, 5)"


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    shapes = [Rectangle(3, 4), Circle(1), Triangle(3, 4, 5), Circle(2), Rectangle(2, 2)]
    print("Фігури, відсортовані за площею (поліморфізм - area() і perimeter() для різних класів):")
    for shape in sorted(shapes):
        print("  ", shape.describe())
    print("Найбільша:", max(shapes), "| repr:", repr(max(shapes)))
    try:
        Shape()
    except TypeError as e:
        print("Shape() ->", e)

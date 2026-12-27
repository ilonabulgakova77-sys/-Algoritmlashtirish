"""Задача 14.5. Клас Vector - двовимірний вектор з перевантаженими операторами.

Запуск: python 14.5.py  (виконує перевірки assert і показує демонстрацію)
"""
import math


def _number(value, name):
    """Перевіряє, що value - скінченне число (int або float, не bool).

    Параметри:
        value: перевіряване значення.
        name (str): назва параметра для повідомлення про помилку.

    Повертає:
        int | float: те саме значення.

    Виняток:
        ValueError: якщо value не число або не скінченне.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} має бути числом, отримано {value!r}")
    if not math.isfinite(value):
        raise ValueError(f"{name} має бути скінченним числом, отримано {value!r}")
    return value


def _is_scalar(value):
    """Повертає True, якщо value - звичайне число (int або float, не bool)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Vector:
    """Двовимірний вектор (x, y); незмінний.

    Оператори: v1 + v2, v1 - v2, -v, abs(v) (довжина), v1 == v2,
    v1 * v2 (скалярний добуток, результат - число), v * k і k * v (множення на число, результат - вектор).
    Рівність порівнює компоненти з малою похибкою, тому вектори нехешовані (не можуть бути ключами словника).

    Атрибути:
        x (int | float): перша координата (лише читання).
        y (int | float): друга координата (лише читання).
    """

    def __init__(self, x, y):
        """Створює вектор.

        Параметри:
            x (int | float): перша координата.
            y (int | float): друга координата.

        Виняток:
            ValueError: якщо координата не є скінченним числом.
        """
        self._x = _number(x, "x")
        self._y = _number(y, "y")

    @property
    def x(self):
        """Перша координата."""
        return self._x

    @property
    def y(self):
        """Друга координата."""
        return self._y

    def dot(self, other):
        """Повертає скалярний добуток із вектором other.

        Параметри:
            other (Vector): другий вектор.

        Виняток:
            ValueError: якщо other не є вектором.
        """
        if not isinstance(other, Vector):
            raise ValueError(f"очікувався Vector, отримано {other!r}")
        return self._x * other._x + self._y * other._y

    def normalized(self):
        """Повертає одиничний вектор того самого напрямку.

        Виняток:
            ValueError: для нульового вектора.
        """
        length = abs(self)
        if length == 0:
            raise ValueError("нульовий вектор не має напрямку")
        return Vector(self._x / length, self._y / length)

    def __add__(self, other):
        """Сума векторів."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self._x + other._x, self._y + other._y)

    def __sub__(self, other):
        """Різниця векторів."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self._x - other._x, self._y - other._y)

    def __mul__(self, other):
        """Вектор * вектор = скалярний добуток (число); вектор * число = вектор."""
        if isinstance(other, Vector):
            return self.dot(other)
        if _is_scalar(other):
            return Vector(self._x * other, self._y * other)
        return NotImplemented

    def __rmul__(self, other):
        """Число * вектор = вектор."""
        if _is_scalar(other):
            return Vector(self._x * other, self._y * other)
        return NotImplemented

    def __neg__(self):
        """Протилежний вектор."""
        return Vector(-self._x, -self._y)

    def __abs__(self):
        """Довжина вектора."""
        return math.hypot(self._x, self._y)

    def __eq__(self, other):
        """Вектори рівні, якщо рівні їхні компоненти (з малою похибкою для float)."""
        if not isinstance(other, Vector):
            return NotImplemented
        return (math.isclose(self._x, other._x, abs_tol=1e-12)
                and math.isclose(self._y, other._y, abs_tol=1e-12))

    __hash__ = None  # рівність із похибкою несумісна з хешуванням

    def __str__(self):
        """Зрозумілий опис для користувача."""
        return f"({self._x:g}, {self._y:g})"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Vector({self._x!r}, {self._y!r})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Vector за допомогою assert."""
    a, b = Vector(1, 2), Vector(3, 4)
    assert a + b == Vector(4, 6)
    assert b - a == Vector(2, 2)
    assert a * b == 11                                            # скалярний добуток
    assert a * 2 == Vector(2, 4) and 2 * a == Vector(2, 4) and a * 0.5 == Vector(0.5, 1)
    assert abs(b) == 5.0
    assert -Vector(1, -2) == Vector(-1, 2)
    assert Vector(0.1 + 0.2, 0) == Vector(0.3, 0)                  # похибка float
    assert Vector(1, 2) != Vector(1, 3)
    assert b.normalized() == Vector(0.6, 0.8)
    assert raises(ValueError, Vector(0, 0).normalized)
    # недопустимі операції
    assert raises(TypeError, lambda: a + 5)
    assert raises(TypeError, lambda: a - "x")
    assert raises(TypeError, lambda: a * "x")
    assert (a == (1, 2)) is False
    assert raises(TypeError, hash, a)
    # некоректне створення
    for bad in (("a", 1), (1, None), (True, 1), (float("nan"), 0), (1, float("inf"))):
        assert raises(ValueError, Vector, *bad), bad
    assert repr(a) == "Vector(1, 2)" and str(Vector(1.5, -2)) == "(1.5, -2)"


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    a, b = Vector(1, 2), Vector(3, 4)
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * b = {a * b}   (скалярний добуток)")
    print(f"a * 3 = {a * 3}, 3 * a = {3 * a}")
    print(f"|b| = {abs(b)}, -a = {-a}, a == Vector(1, 2): {a == Vector(1, 2)}")
    print("repr:", repr(a + b))

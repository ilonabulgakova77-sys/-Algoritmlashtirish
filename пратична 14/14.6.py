"""Задача 14.6. Клас Fraction - звичайний дріб зі скороченням.

Запуск: python 14.6.py  (виконує перевірки assert і показує демонстрацію)
"""
import math
from functools import total_ordering


@total_ordering
class Fraction:
    """Звичайний дріб numerator/denominator, завжди у скороченому вигляді.

    У конструкторі дріб скорочується за НСД, знак переноситься в чисельник
    (знаменник завжди додатний), нульовий знаменник заборонено. Підтримуються
    операції з іншими дробами і цілими числами: +, *, ==, <, >, <=, >=.
    Дріб незмінний.

    Атрибути:
        numerator (int): чисельник (лише читання).
        denominator (int): знаменник > 0 (лише читання).
    """

    def __init__(self, numerator, denominator=1):
        """Створює дріб і скорочує його.

        Параметри:
            numerator (int): чисельник.
            denominator (int): знаменник, не 0 (за замовчуванням 1).

        Виняток:
            ValueError: якщо аргументи не цілі числа або знаменник дорівнює нулю.
        """
        for value, name in ((numerator, "чисельник"), (denominator, "знаменник")):
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{name} має бути цілим числом, отримано {value!r}")
        if denominator == 0:
            raise ValueError("знаменник не може дорівнювати нулю")
        divisor = math.gcd(numerator, denominator)
        sign = -1 if denominator < 0 else 1
        self._num = sign * numerator // divisor
        self._den = abs(denominator) // divisor

    @property
    def numerator(self):
        """Чисельник скороченого дробу."""
        return self._num

    @property
    def denominator(self):
        """Знаменник скороченого дробу (завжди додатний)."""
        return self._den

    @staticmethod
    def _coerce(other):
        """Перетворює int на Fraction; для інших типів (крім Fraction) повертає None."""
        if isinstance(other, Fraction):
            return other
        if isinstance(other, int) and not isinstance(other, bool):
            return Fraction(other)
        return None

    def to_float(self):
        """Повертає значення дробу як float."""
        return self._num / self._den

    def __add__(self, other):
        """Сума дробів (або дробу й цілого): a/b + c/d = (ad + cb)/(bd)."""
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return Fraction(self._num * other._den + other._num * self._den, self._den * other._den)

    __radd__ = __add__

    def __mul__(self, other):
        """Добуток дробів (або дробу й цілого): a/b * c/d = (ac)/(bd)."""
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return Fraction(self._num * other._num, self._den * other._den)

    __rmul__ = __mul__

    def __eq__(self, other):
        """Дроби рівні, якщо рівні їхні скорочені чисельники й знаменники (Fraction(2) == 2)."""
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return self._num == other._num and self._den == other._den

    def __lt__(self, other):
        """Порівняння a/b < c/d зводиться до a*d < c*b (знаменники додатні)."""
        other = self._coerce(other)
        if other is None:
            return NotImplemented
        return self._num * other._den < other._num * self._den

    def __hash__(self):
        """Хеш, узгоджений з __eq__ (у тому числі з цілими числами)."""
        if self._den == 1:
            return hash(self._num)
        return hash((self._num, self._den))

    def __str__(self):
        """Зрозумілий опис: "3/4" або "3" для цілих значень."""
        if self._den == 1:
            return str(self._num)
        return f"{self._num}/{self._den}"

    def __repr__(self):
        """Однозначний опис для відлагодження."""
        return f"Fraction({self._num}, {self._den})"


def raises(exc, func, *args):
    """Повертає True, якщо func(*args) піднімає виняток exc."""
    try:
        func(*args)
    except exc:
        return True
    return False


def run_checks():
    """Перевіряє клас Fraction за допомогою assert."""
    assert Fraction(2, 4) == Fraction(1, 2) and str(Fraction(2, 4)) == "1/2"
    assert Fraction(6, 3).numerator == 2 and Fraction(6, 3).denominator == 1
    assert (Fraction(1, -2).numerator, Fraction(1, -2).denominator) == (-1, 2)   # знак у чисельнику
    assert (Fraction(-1, -2).numerator, Fraction(-1, -2).denominator) == (1, 2)
    assert repr(Fraction(0, 5)) == "Fraction(0, 1)"
    assert Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6)
    assert Fraction(1, 3) + Fraction(2, 3) == 1 and str(Fraction(1, 3) + Fraction(2, 3)) == "1"
    assert Fraction(2, 3) * Fraction(3, 4) == Fraction(1, 2)
    assert Fraction(1, 2) + 1 == Fraction(3, 2) and 2 * Fraction(1, 4) == Fraction(1, 2)
    assert Fraction(1, 3) < Fraction(1, 2) and Fraction(-1, 2) < Fraction(1, 3)
    assert Fraction(3, 4) > Fraction(2, 3) and Fraction(1, 2) <= Fraction(2, 4)
    assert [str(f) for f in sorted([Fraction(1, 2), Fraction(1, 3), Fraction(3, 4)])] == ["1/3", "1/2", "3/4"]
    assert Fraction(3, 4).to_float() == 0.75
    assert Fraction(2, 1) == 2 and hash(Fraction(2, 1)) == hash(2)
    assert len({Fraction(1, 2), Fraction(2, 4)}) == 1
    assert (Fraction(1, 2) == 0.5) is False and raises(TypeError, lambda: Fraction(1, 2) + 0.5)
    # некоректне створення
    assert raises(ValueError, Fraction, 1, 0)
    assert raises(ValueError, Fraction, 0, 0)
    for bad in ((1.5, 2), (1, 2.0), ("1", 2), (True, 2), (None, 1)):
        assert raises(ValueError, Fraction, *bad), bad


if __name__ == "__main__":
    run_checks()
    print("Усі перевірки пройдено.")
    a, b = Fraction(1, 2), Fraction(1, 3)
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")
    print(f"a * b = {a * b}")
    print(f"a == Fraction(2, 4): {a == Fraction(2, 4)}, a < b: {a < b}, a > b: {a > b}")
    print(f"Fraction(6, 8) -> {Fraction(6, 8)} (скорочено), repr: {Fraction(6, 8)!r}")
    print(f"to_float: {Fraction(3, 4).to_float()}")
    try:
        Fraction(1, 0)
    except ValueError as e:
        print("Fraction(1, 0) ->", e)

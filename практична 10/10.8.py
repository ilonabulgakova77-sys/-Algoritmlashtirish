"""Задача 10.8. is_palindrome(s): паліндром.

Кожну функцію реалізовано двома способами: ітеративно (*_iter) і рекурсивно (*_rec).
Запуск: python 10.8.py  (виконує assert-тести й перевіряє, що обидва варіанти збігаються)
"""


def raises_value_error(func, *args):
    """Повертає True, якщо func(*args) піднімає ValueError."""
    try:
        func(*args)
    except ValueError:
        return True
    return False


def clean_letters(s):
    """Залишає в рядку лише літери в нижньому регістрі.

    Параметри:
        s (str): довільний рядок.

    Повертає:
        str: рядок з літер s, приведених до нижнього регістру
            (пробіли, цифри й знаки пунктуації відкинуто).
    """
    result = ""
    for ch in s:
        if ch.isalpha():
            result += ch.lower()
    return result


def is_palindrome_iter(s):
    """Перевіряє, чи є рядок паліндромом, ітеративно (два індекси назустріч).

    Регістр, пробіли, цифри та знаки пунктуації ігноруються.

    Параметри:
        s (str): довільний рядок.

    Повертає:
        bool: True, якщо літери читаються однаково в обидва боки
            (порожній рядок - паліндром).
    """
    t = clean_letters(s)
    i = 0
    j = len(t) - 1
    while i < j:
        if t[i] != t[j]:
            return False
        i += 1
        j -= 1
    return True


def is_palindrome_rec(s):
    """Перевіряє, чи є рядок паліндромом, рекурсивно.

    Порівнює першу й останню літери та перевіряє середину рядка.
    Регістр, пробіли, цифри та знаки пунктуації ігноруються.

    Параметри:
        s (str): довільний рядок (глибина рекурсії ~ довжина / 2).

    Повертає:
        bool: True, якщо літери читаються однаково в обидва боки
            (порожній рядок - паліндром).
    """
    t = clean_letters(s)
    if len(t) < 2:
        return True
    if t[0] != t[-1]:
        return False
    return is_palindrome_rec(t[1:-1])


def run_tests():
    for f in (is_palindrome_iter, is_palindrome_rec):
        assert f("ротатор") is True
        assert f("програма") is False
        assert f("") is True
        assert f("а") is True
        assert f("аб") is False
        assert f("Level") is True
        assert f("А роза упала на лапу Азора") is True
        assert f("Madam, I'm Adam") is True
        assert f("12 21") is True
        assert f("ab, ba!") is True
        assert f("ab, bc!") is False
    for s in ["", "a", "ab", "aba", "abca", "Так", "Хах", "Hello", "noon", "Never odd or even"]:
        assert is_palindrome_iter(s) == is_palindrome_rec(s)


if __name__ == "__main__":
    run_tests()
    print("Усі тести пройдено: ітеративний і рекурсивний варіанти збігаються.")

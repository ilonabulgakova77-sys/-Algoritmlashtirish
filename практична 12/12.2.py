"""Задача 12.2. Частота слів у тексті; слова, що зустрічаються більше одного разу.

Структура даних: словник (dict) "слово -> кількість".
Обґрунтування: слова - ключі, потрібен доступ до лічильника за O(1) в середньому; множина
не підходить, бо втрачає кількість, а список слів дав би O(n^2) через пошук.
Складність: O(L) за часом, де L - довжина тексту (розбиття на слова й підрахунок), O(w) пам'яті
(w - кількість різних слів).
Слова порівнюються без урахування регістру, пунктуація по краях слів відкидається.
Запуск: python 12.2.py  (виконує assert-тести й показує результат)
"""

# Тестові дані з умови
TEXT = "алгоритм це послідовність дій алгоритм має бути скінченним"
A = [3, 1, 4, 1, 5, 9, 2, 6, 5]
B = [1, 5, 7, 9, 11]
STUDENTS = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


PUNCTUATION = ".,;:!?\"'()[]{}«»—-…"


def split_words(text):
    """Розбиває текст на слова в нижньому регістрі без пунктуації по краях.

    Параметри:
        text (str): довільний текст.

    Повертає:
        list[str]: слова за порядком появи (порожні фрагменти відкидаються).
    """
    words = []
    for raw in text.split():
        word = raw.strip(PUNCTUATION).lower()
        if word:
            words.append(word)
    return words


def word_frequency(text):
    """Підраховує частоту кожного слова в тексті.

    Параметри:
        text (str): довільний текст.

    Повертає:
        dict[str, int]: словник "слово -> кількість" у порядку першої появи слів.
    """
    freq = {}
    for word in split_words(text):
        freq[word] = freq.get(word, 0) + 1
    return freq


def repeated_words(text):
    """Повертає слова, що зустрічаються в тексті більше одного разу.

    Параметри:
        text (str): довільний текст.

    Повертає:
        dict[str, int]: словник "слово -> кількість" (кількість > 1) у порядку першої появи.
    """
    result = {}
    for word, count in word_frequency(text).items():
        if count > 1:
            result[word] = count
    return result


def run_tests():
    assert repeated_words(TEXT) == {"алгоритм": 2}
    freq = word_frequency(TEXT)
    assert len(freq) == 7 and sum(freq.values()) == 8
    assert repeated_words("а б а б а") == {"а": 3, "б": 2}
    assert repeated_words("Привіт, привіт!") == {"привіт": 2}   # регістр і пунктуація
    assert repeated_words("один два три") == {}
    assert repeated_words("") == {}
    assert repeated_words("   ") == {}
    assert word_frequency("— а — а") == {"а": 2}                  # тире не є словом


if __name__ == "__main__":
    run_tests()

    for word, count in repeated_words(TEXT).items():
        print(f"{word} -> {count}")

    print()
    print(__doc__.strip())

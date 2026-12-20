"""Задача 13.6. read_int(prompt): повторне запитування цілого числа до коректного вводу.

Обробка помилок: ValueError від int() перехоплюється, після чого запит повторюється.
(Файлів у цій задачі немає, тому FileNotFoundError не потрібен.)
Функція приймає input_func, тож у тестах замість справжнього input() використовується
заздалегідь підготовлений список "введень". Закінчення вводу (EOFError) не перехоплюється -
інакше цикл був би нескінченним.
Запуск тестів і демонстрації: python 13.6.py;  інтерактивно: python 13.6.py interactive
Запуск: python 13.6.py
"""
import sys


def read_int(prompt, input_func=input):
    """Запитує ціле число, доки користувач не введе коректне значення.

    Параметри:
        prompt (str): текст запрошення.
        input_func (callable): функція введення; за замовчуванням input (у тестах - підміна).

    Повертає:
        int: введене ціле число (пробіли по краях і знак +/- допускаються).

    Після некоректного вводу запрошення повторюється з префіксом
    "Помилка: введіть ціле число. ".
    """
    current = prompt
    while True:
        text = input_func(current)
        try:
            return int(text)
        except ValueError:
            current = "Помилка: введіть ціле число. " + prompt


class ScriptedInput:
    """Імітує input(): віддає заздалегідь підготовлені введення й запам'ятовує запрошення."""

    def __init__(self, answers):
        self.answers = list(answers)
        self.prompts = []

    def __call__(self, prompt=""):
        self.prompts.append(prompt)
        if not self.answers:
            raise EOFError("введення закінчилось")
        return self.answers.pop(0)


def run_tests():
    err = "Помилка: введіть ціле число. Число: "

    fake = ScriptedInput(["42"])
    assert read_int("Число: ", fake) == 42 and fake.prompts == ["Число: "]

    fake = ScriptedInput(["abc", "", "3.5", "-7"])                 # три помилки, потім коректне
    assert read_int("Число: ", fake) == -7
    assert fake.prompts == ["Число: ", err, err, err]

    assert read_int("Число: ", ScriptedInput(["  42  "])) == 42   # пробіли по краях
    assert read_int("Число: ", ScriptedInput(["+5"])) == 5
    assert read_int("Число: ", ScriptedInput(["0"])) == 0         # нуль - коректне число
    assert read_int("Число: ", ScriptedInput(["1e3", "1000"])) == 1000

    # якщо введення закінчилось, а коректного числа не було - EOFError (не нескінченний цикл)
    try:
        read_int("Число: ", ScriptedInput(["x", "y"]))
        assert False, "очікувався EOFError"
    except EOFError:
        pass


if __name__ == "__main__":
    run_tests()

    fake = ScriptedInput(["abc", "3.5", "", "25"])
    result = read_int("Введіть ціле число: ", fake)
    print(f"введення: ['abc', '3.5', '', '25'] -> результат {result}")
    print("запрошення, які бачив би користувач:")
    for p in fake.prompts:
        print("  ", p)
    if sys.argv[1:] == ["interactive"]:
        print("Ви ввели:", read_int("Введіть ціле число: "))

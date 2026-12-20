"""Задача 13.1. Сума, кількість, максимум і мінімум чисел із файлу.

Обробка помилок: FileNotFoundError (файлу немає) і ValueError (у файлі не число або
файл не в UTF-8) перехоплюються окремими except; функція повертає словник із полем "error"
(None, якщо все гаразд) і не "падає".
Запуск: python 13.1.py
"""
from pathlib import Path
import tempfile


# ---------------------------------------------------------------- підготовка demo/
DEMO_DIR = Path(__file__).resolve().parent / "demo"

DEMO_FILES = {
    "numbers.txt": "10 -3 7 0 25 -8 14\n",
    "text.txt": (
        "Алгоритм — це послідовність дій.\n"
        "Програма записує алгоритм мовою Python.\n"
        "Файли зберігають дані між запусками.\n"
    ),
    "students.csv": "прізвище,бал\nШевченко,92\nКоваль,74\nБондар,92\nТкач,58\n",
    "broken.txt": "10 abc 7 3.5 25 -- 14\n",  # навмисно зіпсований
}


def prepare_demo(folder=DEMO_DIR):
    """Створює папку demo/ з тестовими файлами (існуючі файли перезаписуються).

    Параметри:
        folder (Path | str): папка, у якій створюються файли.

    Повертає:
        list[Path]: шляхи створених файлів.
    """
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    created = []
    for name, content in DEMO_FILES.items():
        path = folder / name
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        created.append(path)
    return created

def write_text(path, text):
    """Записує текст у файл (допоміжна функція для тестів)."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def read_text(path):
    """Читає текст із файлу (допоміжна функція для тестів)."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def numbers_stats(path, number_type=int):
    """Читає з файлу числа (через пробіли/рядки) і обчислює статистику.

    Параметри:
        path (Path | str): шлях до текстового файлу в UTF-8.
        number_type (type): int (за замовчуванням) або float - як розбирати числа.

    Повертає:
        dict: "sum", "count", "max", "min" та "error". Якщо помилка (немає файлу, некоректні
            дані, файл порожній), "error" містить повідомлення, а числові поля - None/0.
    """
    empty = {"sum": None, "count": 0, "max": None, "min": None}
    try:
        with open(path, "r", encoding="utf-8") as f:
            tokens = f.read().split()
        numbers = [number_type(t) for t in tokens]
    except FileNotFoundError:
        return {**empty, "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {**empty, "error": f"некоректні дані: {e}"}
    if not numbers:
        return {**empty, "error": "файл не містить чисел"}
    return {"sum": sum(numbers), "count": len(numbers), "max": max(numbers), "min": min(numbers), "error": None}


def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        prepare_demo(tmp)
        r = numbers_stats(tmp / "numbers.txt")
        assert r == {"sum": 45, "count": 7, "max": 25, "min": -8, "error": None}

        write_text(tmp / "multi.txt", "1 2\n3\n\n  4  \n")          # кілька рядків, зайві пробіли
        assert numbers_stats(tmp / "multi.txt")["sum"] == 10
        write_text(tmp / "one.txt", "-5")
        assert numbers_stats(tmp / "one.txt") == {"sum": -5, "count": 1, "max": -5, "min": -5, "error": None}
        write_text(tmp / "floats.txt", "1.5 2.5")
        assert numbers_stats(tmp / "floats.txt", float)["sum"] == 4.0

        # помилки: файлу немає / сміття / порожній / не UTF-8
        r = numbers_stats(tmp / "немає.txt")
        assert r["error"].startswith("файл не знайдено") and r["sum"] is None and r["count"] == 0
        assert numbers_stats(tmp / "broken.txt")["error"].startswith("некоректні дані")
        write_text(tmp / "empty.txt", "")
        assert numbers_stats(tmp / "empty.txt")["error"] == "файл не містить чисел"
        with open(tmp / "binary.txt", "wb") as f:
            f.write(b"\xff\xfe\x00")
        assert numbers_stats(tmp / "binary.txt")["error"].startswith("некоректні дані")


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    r = numbers_stats(DEMO_DIR / "numbers.txt")
    print(f"numbers.txt: сума {r['sum']}, кількість {r['count']}, max {r['max']}, min {r['min']}")
    print("немає.txt:  ", numbers_stats(DEMO_DIR / "немає.txt")["error"])
    print("broken.txt: ", numbers_stats(DEMO_DIR / "broken.txt")["error"])

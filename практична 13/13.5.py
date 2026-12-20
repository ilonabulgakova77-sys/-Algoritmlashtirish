"""Задача 13.5. Сортування чисел із файлу та запис в інший файл без перезапису (режим "x").

Режим "x" створює файл лише якщо його ще немає; якщо він існує, Python піднімає
FileExistsError - це дає змогу попередити користувача й не втратити дані.
Обробка помилок: FileNotFoundError, ValueError - окремими except, плюс FileExistsError.
Вхідний файл читається й перевіряється до створення вихідного, тому при помилці
порожній вихідний файл не з'являється.
Запуск: python 13.5.py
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


def sort_numbers_file(src, dst, number_type=int):
    """Читає числа з файлу src, сортує їх і записує в новий файл dst.

    Параметри:
        src (Path | str): вхідний файл із числами через пробіли (UTF-8).
        dst (Path | str): вихідний файл; якщо вже існує - не перезаписується.
        number_type (type): int (за замовчуванням) або float.

    Повертає:
        dict: "sorted" (відсортований список або None), "written" (bool),
            "warning" (повідомлення, якщо dst існує, інакше None), "error" (інша помилка або None).
    """
    numbers = None
    try:
        with open(src, "r", encoding="utf-8") as f:
            numbers = [number_type(t) for t in f.read().split()]
        numbers.sort()
        with open(dst, "x", encoding="utf-8") as f:
            f.write(" ".join(str(x) for x in numbers) + "\n")
    except FileNotFoundError as e:
        return {"sorted": None, "written": False, "warning": None, "error": f"не знайдено: {e.filename}"}
    except ValueError as e:
        return {"sorted": None, "written": False, "warning": None, "error": f"некоректні дані: {e}"}
    except FileExistsError:
        return {"sorted": numbers, "written": False,
                "warning": f"попередження: файл {dst} уже існує, його не перезаписано", "error": None}
    return {"sorted": numbers, "written": True, "warning": None, "error": None}


def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        prepare_demo(tmp)
        out = tmp / "sorted.txt"
        r = sort_numbers_file(tmp / "numbers.txt", out)
        assert r == {"sorted": [-8, -3, 0, 7, 10, 14, 25], "written": True, "warning": None, "error": None}
        assert read_text(out) == "-8 -3 0 7 10 14 25\n"

        # повторний запуск: файл існує - попередження, вміст не змінено
        write_text(tmp / "other.txt", "3 2 1")
        r = sort_numbers_file(tmp / "other.txt", out)
        assert r["written"] is False and r["warning"].startswith("попередження") and r["error"] is None
        assert r["sorted"] == [1, 2, 3]
        assert read_text(out) == "-8 -3 0 7 10 14 25\n"

        # дробові числа, порожній вхід
        write_text(tmp / "f.txt", "3.5 1.5 2")
        assert sort_numbers_file(tmp / "f.txt", tmp / "f_out.txt", float)["sorted"] == [1.5, 2.0, 3.5]
        write_text(tmp / "empty.txt", "")
        assert sort_numbers_file(tmp / "empty.txt", tmp / "empty_out.txt")["sorted"] == []
        assert read_text(tmp / "empty_out.txt") == "\n"

        # помилки: вихідний файл при цьому не створюється
        r = sort_numbers_file(tmp / "немає.txt", tmp / "o1.txt")
        assert r["error"].startswith("не знайдено") and not (tmp / "o1.txt").exists()
        r = sort_numbers_file(tmp / "broken.txt", tmp / "o2.txt")
        assert r["error"].startswith("некоректні дані") and not (tmp / "o2.txt").exists()
        r = sort_numbers_file(tmp / "numbers.txt", tmp / "немає_каталогу" / "o3.txt")
        assert r["error"].startswith("не знайдено") and r["written"] is False


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    out = DEMO_DIR / "numbers_sorted.txt"
    if out.exists():
        out.unlink()                                   # щоб демонстрація була однаковою при кожному запуску
    for attempt in (1, 2):
        r = sort_numbers_file(DEMO_DIR / "numbers.txt", out)
        print(f"спроба {attempt}: записано={r['written']}, {r['warning'] or 'без попереджень'}")
    print("вміст:", read_text(out).strip())

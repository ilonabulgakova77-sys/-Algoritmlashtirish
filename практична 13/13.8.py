"""Задача 13.8. Збереження словника студентів у JSON і перевірка читання назад.

JSON записується з ensure_ascii=False (кирилиця читабельна, а не \uXXXX) та indent=2.
Обробка помилок: FileNotFoundError і ValueError (json.JSONDecodeError та UnicodeDecodeError -
підкласи ValueError) - окремими except. Спочатку дані перетворюються на рядок і лише потім
відкривається файл: якщо дані не серіалізуються (TypeError), старий файл не пошкоджується.
Обмеження JSON: ключі словника стають рядками, тому {1: "a"} після читання буде {"1": "a"}.
Запуск: python 13.8.py
"""
import json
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


def save_students_json(path, students):
    """Записує словник у JSON-файл (UTF-8, ensure_ascii=False, indent=2).

    Параметри:
        path (Path | str): шлях до файлу (перезаписується).
        students (dict): дані для збереження (значення мають бути серіалізованими в JSON;
            інакше виникає TypeError, який не перехоплюється).

    Повертає:
        dict: "error" (None, якщо все гаразд).
    """
    try:
        text = json.dumps(students, ensure_ascii=False, indent=2)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except FileNotFoundError:
        return {"error": f"не вдалося записати, шлях не існує: {path}"}
    except ValueError as e:
        return {"error": f"некоректні дані: {e}"}
    return {"error": None}


def load_students_json(path):
    """Читає дані з JSON-файлу.

    Параметри:
        path (Path | str): шлях до файлу в UTF-8.

    Повертає:
        dict: "data" (прочитані дані або None) та "error".
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {"data": None, "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {"data": None, "error": f"некоректний JSON: {e}"}
    return {"data": data, "error": None}


def roundtrip_ok(path, students):
    """Зберігає словник, читає його назад і перевіряє, що дані збігаються.

    Параметри:
        path (Path | str): шлях до файлу.
        students (dict): дані для перевірки.

    Повертає:
        dict: "ok" (True, якщо прочитані дані дорівнюють вихідним) та "error".
    """
    saved = save_students_json(path, students)
    if saved["error"] is not None:
        return {"ok": False, "error": saved["error"]}
    loaded = load_students_json(path)
    if loaded["error"] is not None:
        return {"ok": False, "error": loaded["error"]}
    return {"ok": loaded["data"] == students, "error": None}


def run_tests():
    students = {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        path = tmp / "students.json"
        assert roundtrip_ok(path, students) == {"ok": True, "error": None}
        assert load_students_json(path)["data"] == students

        # формат файлу: кирилиця без \u-екранування, відступ 2 пробіли
        text = read_text(path)
        assert "Шевченко" in text and "\\u" not in text
        assert text.startswith('{\n  "Шевченко": 92,\n')
        save_students_json(path, {"А": 1, "Б": 2})
        assert read_text(path) == '{\n  "А": 1,\n  "Б": 2\n}\n'
        save_students_json(path, {})
        assert read_text(path) == "{}\n"
        assert roundtrip_ok(path, {})["ok"] is True

        # обмеження JSON: цілий ключ стає рядком, тому дані не збігаються
        assert roundtrip_ok(path, {1: 5}) == {"ok": False, "error": None}

        # помилки читання/запису
        write_text(path, "{ це не json")
        assert load_students_json(path)["error"].startswith("некоректний JSON")
        assert load_students_json(tmp / "немає.json")["error"].startswith("файл не знайдено")
        assert save_students_json(tmp / "немає_каталогу" / "s.json", students)["error"].startswith("не вдалося записати")

        # несеріалізоване значення: TypeError не перехоплюється, а старий файл не пошкоджується
        save_students_json(path, students)
        before = read_text(path)
        try:
            save_students_json(path, {"a": {1, 2}})
            assert False, "очікувався TypeError"
        except TypeError:
            pass
        assert read_text(path) == before


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    students = {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}
    path = DEMO_DIR / "students.json"
    print("збереження:", save_students_json(path, students))
    print("вміст файлу:")
    print(read_text(path), end="")
    print("прочитано назад:", load_students_json(path)["data"])
    print("дані збігаються:", roundtrip_ok(path, students)["ok"])

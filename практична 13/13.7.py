"""Задача 13.7. CSV студентів: словник "прізвище -> бал" і середній бал.

Обробка помилок: FileNotFoundError і ValueError (не UTF-8 файл) - окремими except на рівні
файлу. Некоректний рядок (бал не є цілим числом, не 2 поля, порожнє або повторне прізвище)
не зупиняє читання: він пропускається, а повідомлення додається в "errors" з номером рядка.
Перший рядок файлу - заголовок (has_header=True). Середній бал рахується лише за коректними рядками.
Запуск: python 13.7.py
"""
import csv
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


def parse_student_row(row):
    """Перетворює рядок CSV на пару (прізвище, бал).

    Параметри:
        row (list[str]): поля одного рядка CSV.

    Повертає:
        tuple[str, int]: (прізвище, бал).

    Виняток:
        ValueError: якщо полів не два, прізвище порожнє або бал не є цілим числом.
    """
    if len(row) != 2:
        raise ValueError(f"очікувалось 2 поля, отримано {len(row)}")
    name = row[0].strip()
    if not name:
        raise ValueError("порожнє прізвище")
    try:
        score = int(row[1].strip())
    except ValueError:
        raise ValueError(f"бал не є цілим числом: {row[1]!r}") from None
    return name, score


def read_students_csv(path, has_header=True):
    """Читає CSV "прізвище,бал" і повертає словник та середній бал.

    Параметри:
        path (Path | str): шлях до CSV-файлу в UTF-8.
        has_header (bool): True - перший рядок є заголовком і пропускається.

    Повертає:
        dict: "scores" (dict прізвище -> бал), "average" (float або None, якщо немає даних),
            "errors" (list повідомлень про пропущені рядки), "error" (помилка файлу або None).
    """
    scores = {}
    row_errors = []
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            first = True
            for row in reader:
                if first:
                    first = False
                    if has_header:
                        continue
                if not row:
                    continue                                   # порожній рядок
                try:
                    name, score = parse_student_row(row)
                except ValueError as e:
                    row_errors.append(f"рядок {reader.line_num}: {e}")
                    continue
                if name in scores:
                    row_errors.append(f"рядок {reader.line_num}: повторне прізвище {name!r}")
                    continue
                scores[name] = score
    except FileNotFoundError:
        return {"scores": {}, "average": None, "errors": [], "error": f"файл не знайдено: {path}"}
    except ValueError as e:
        return {"scores": {}, "average": None, "errors": [], "error": f"некоректні дані: {e}"}
    average = sum(scores.values()) / len(scores) if scores else None
    return {"scores": scores, "average": average, "errors": row_errors, "error": None}


def run_tests():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        prepare_demo(tmp)
        r = read_students_csv(tmp / "students.csv")
        assert r["scores"] == {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}
        assert r["average"] == 79.0 and r["errors"] == [] and r["error"] is None

        # бал не є числом: рядок пропускається, решта читається
        write_text(tmp / "bad.csv", "прізвище,бал\nА,90\nБ,abc\nВ,70\nГ\nД,\n")
        r = read_students_csv(tmp / "bad.csv")
        assert r["scores"] == {"А": 90, "В": 70} and r["average"] == 80.0
        assert len(r["errors"]) == 3
        assert r["errors"][0].startswith("рядок 3:") and "'abc'" in r["errors"][0]
        assert r["errors"][1] == "рядок 5: очікувалось 2 поля, отримано 1"
        assert r["errors"][2].startswith("рядок 6:")

        # пробіли, лапки з комою в прізвищі, порожні рядки, дробовий бал, повтор прізвища
        write_text(tmp / "misc.csv", 'прізвище,бал\n Ткач , 58 \n\n"Іваненко, І.",70\nТкач,60\nК,7.5\n')
        r = read_students_csv(tmp / "misc.csv")
        assert r["scores"] == {"Ткач": 58, "Іваненко, І.": 70}
        assert "повторне прізвище" in r["errors"][0] and "'7.5'" in r["errors"][1]

        # без заголовка; лише заголовок; порожній файл
        write_text(tmp / "nohead.csv", "А,10\nБ,20\n")
        assert read_students_csv(tmp / "nohead.csv", has_header=False)["average"] == 15.0
        write_text(tmp / "head_only.csv", "прізвище,бал\n")
        r = read_students_csv(tmp / "head_only.csv")
        assert r["scores"] == {} and r["average"] is None and r["error"] is None
        write_text(tmp / "empty.csv", "")
        assert read_students_csv(tmp / "empty.csv")["average"] is None

        # помилки файлу
        assert read_students_csv(tmp / "немає.csv")["error"].startswith("файл не знайдено")
        with open(tmp / "binary.csv", "wb") as f:
            f.write(b"\xff\xfe\x00")
        assert read_students_csv(tmp / "binary.csv")["error"].startswith("некоректні дані")


if __name__ == "__main__":
    run_tests()

    prepare_demo()
    r = read_students_csv(DEMO_DIR / "students.csv")
    print("словник:", r["scores"])
    print(f"середній бал: {r['average']:.2f}")
    bad = DEMO_DIR / "students_bad.csv"
    with open(bad, "w", encoding="utf-8") as f:
        f.write("прізвище,бал\nШевченко,92\nКоваль,сімдесят\nТкач,58\n")
    r = read_students_csv(bad)
    print("файл із помилкою в балі:", r["scores"], "середній", r["average"])
    for message in r["errors"]:
        print("  пропущено ->", message)

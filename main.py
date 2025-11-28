# main.py
import os
from helpers import triangle_exists, triangle_area, translate

FILENAME = "MyData"


def read_data_from_file():
    """
    Повертає кортеж (lang, a1, b1, c1, a2, b2, c2), якщо файл існує і дані коректні.
    Якщо файл відсутній або дані некоректні – повертає None.

    Структура файлу MyData (усі через пробіл в одному рядку):
        lang a1 b1 c1 a2 b2 c2
    Наприклад:
        uk 4 5 6 3 6 5
    """
    if not os.path.exists(FILENAME):
        return None

    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            parts = f.read().split()

        if len(parts) != 7:
            return None

        lang = parts[0]
        a1, b1, c1, a2, b2, c2 = map(float, parts[1:])

        # Перевірка існування трикутників
        if not (triangle_exists(a1, b1, c1) and triangle_exists(a2, b2, c2)):
            return None

        return lang, a1, b1, c1, a2, b2, c2
    except Exception:
        # будь-яка помилка при читанні/конвертації = некоректні дані
        return None


def write_data_to_file(lang, a1, b1, c1, a2, b2, c2):
    """Записує дані у файл MyData в зручному для нас форматі."""
    with open(FILENAME, "w", encoding="utf-8") as f:
        f.write(f"{lang} {a1} {b1} {c1} {a2} {b2} {c2}\n")


def main():
    data = read_data_from_file()

    # --- Випадок 1: файлу немає або дані некоректні (приклад 1) ---
    if data is None:
        print("Файл MyData відсутній або містить некоректні дані.")
        # Вводимо дані (підказки українською)
        a1, b1, c1 = map(
            float,
            input(
                "Введіть величини сторін першого трикутника (a1, b1, c1): "
            ).replace(",", " ").split()
        )
        a2, b2, c2 = map(
            float,
            input(
                "Введіть величини сторін другого трикутника (a2, b2, c2): "
            ).replace(",", " ").split()
        )
        lang = input(
            "Введіть мову інтерфейсу (uk для української, en для англійської): "
        ).strip().lower()

        # Перевіряємо існування трикутників
        if not triangle_exists(a1, b1, c1) or not triangle_exists(a2, b2, c2):
            print("Помилка: трикутники з такими сторонами не можуть існувати.")
            return

        write_data_to_file(lang, a1, b1, c1, a2, b2, c2)
        print(f"Дані збережено в файл {FILENAME}. Запустіть програму ще раз.")
        return

    # --- Випадок 2: успішне читання з MyData (приклад 2) ---
    lang, a1, b1, c1, a2, b2, c2 = data

    # Назва мови інтерфейсу (якщо lang некоректний – повернеться українська)
    lang_name = translate("lang_name", lang)
    print(f"Мова: {lang_name}")

    print(translate("triangle1_sides", lang), a1, b1, c1)
    print(translate("triangle2_sides", lang), a2, b2, c2)

    s1 = triangle_area(a1, b1, c1)
    s2 = triangle_area(a2, b2, c2)

    print(f"{translate('area1', lang)} {s1:.2f}")
    print(f"{translate('area2', lang)} {s2:.2f}")

    if abs(s1 - s2) < 1e-6:
        print(translate("area_equal", lang))
    elif s1 > s2:
        print(translate("area1_greater", lang))
    else:
        print(translate("area2_greater", lang))


if __name__ == "__main__":
    main()

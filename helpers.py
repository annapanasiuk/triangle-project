# helpers.py
import math

# Словник перекладів: ключ → { 'uk': ..., 'en': ... }
TRANSLATIONS = {
    "lang_name": {
        "uk": "Українська",
        "en": "English",
    },
    "triangle1_sides": {
        "uk": "Величини сторін першого трикутника (a1, b1, c1):",
        "en": "Sides of the first triangle (a1, b1, c1):",
    },
    "triangle2_sides": {
        "uk": "Величини сторін другого трикутника (a2, b2, c2):",
        "en": "Sides of the second triangle (a2, b2, c2):",
    },
    "area1": {
        "uk": "Площа першого трикутника:",
        "en": "Area of the first triangle:",
    },
    "area2": {
        "uk": "Площа другого трикутника:",
        "en": "Area of the second triangle:",
    },
    "area_equal": {
        "uk": "Площі трикутників однакові.",
        "en": "The areas of the triangles are equal.",
    },
    "area1_greater": {
        "uk": "Площа першого трикутника більша другого.",
        "en": "The area of the first triangle is greater than the second.",
    },
    "area2_greater": {
        "uk": "Площа другого трикутника більша першого.",
        "en": "The area of the second triangle is greater than the first.",
    },
}


def translate(key: str, lang: str) -> str:
    """
    Повертає рядок для заданого ключа і мови.
    Якщо мову вказано некоректно або ключ невідомий – повертає український варіант.
    """
    lang = lang.lower()
    if key in TRANSLATIONS:
        if lang in TRANSLATIONS[key]:
            return TRANSLATIONS[key][lang]
        return TRANSLATIONS[key]["uk"]
    return key


def triangle_exists(a: float, b: float, c: float) -> bool:
    """Перевірка існування трикутника за трьома сторонами."""
    return (
        a > 0 and b > 0 and c > 0
        and a + b > c
        and a + c > b
        and b + c > a
    )


def triangle_area(a: float, b: float, c: float) -> float:
    """Обчислення площі трикутника за формулою Герона."""
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

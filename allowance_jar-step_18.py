# === Stage 18: Слияние записей ===
# Project: AllowanceJar
from typing import Any


def merge_records(
    base: dict[str, Any],
    other: dict[str, Any],
    field: str,
    winner: str,
) -> dict[str, Any]:
    """
    Объединить две записи «ребёнок», выбрав победителя для каждого поля.

    Параметры:
        base    - исходная запись (dict),
        other   - вторая запись (dict),
        field   - имя поля, значение которого нужно определить,
        winner  - 'base' или 'other' - чей выбор победит.

    Возвращает:
        Новая запись, являющаяся копияй base с обновлённым полем field.
    """
    if winner not in ("base", "other"):
        raise ValueError("winner должен быть 'base' или 'other'")

    new_record = dict(base)
    if winner == "base":
        new_record[field] = base[field]
    else:
        new_record[field] = other[field]

    return new_record


def merge_children(
    child_a: dict[str, Any],
    child_b: dict[str, Any],
    field: str,
    winner: str,
) -> dict[str, Any]:
    """
    Специализированная функция для объединения двух записей «ребёнок».

    Параметры:
        child_a  - первый «ребёнок» (dict с полями: имя, возраст, сумма в неделю, цель),
        child_b  - второй «ребёнок» (dict с теми же полями),
        field    - имя поля, значение которого нужно определить,
        winner   - 'a' или 'b' - чей выбор победит.

    Возвращает:
        Новая запись «ребёнок», являющаяся копией child_a с обновлённым полем field.
    """
    if winner not in ("a", "b"):
        raise ValueError("winner должен быть 'a' или 'b'")

    merged = merge_records(child_a, child_b, field, "base" if winner == "a" else "other")
    return merged


if __name__ == "__main__":
    kid1 = {"имя": "Аня", "возраст": 8, "сумма в неделю": 500, "цель": "Велосипед"}
    kid2 = {"имя": "Борис", "возраст": 10, "сумма в неделю": 700, "цель": "Игровая"}

    winner_имя = merge_children(kid1, kid2, "имя", "b")
    winner_цель = merge_children(kid1, kid2, "цель", "a")

    print(winner_имя)
    print(winner_цель)

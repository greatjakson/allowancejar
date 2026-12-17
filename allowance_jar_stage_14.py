# === Stage 14: Группировка ===
# Project: AllowanceJar
from collections import Counter


def group_children_by_age(children):
    """Группирует список детей по возрасту и подсчитывает их количество."""
    counts = Counter(child["age"] for child in children)
    return dict(sorted(counts.items()))


def group_children_by_age_verbose(children):
    """Группирует детей по возрасту и выводит подробную статистику."""
    counts = group_children_by_age(children)
    for age, count in counts.items():
        print(f"Возраст {age}: {count} ребёнок(ов)")
    return counts


if __name__ == "__main__":
    kids = [
        {"name": "Alice", "age": 8, "weekly_allowance": 5, "goal": "Игры"},
        {"name": "Bob", "age": 8, "weekly_allowance": 5, "goal": "Книги"},
        {"name": "Cara", "age": 10, "weekly_allowance": 7, "goal": "Модели"},
        {"name": "Dan", "age": 10, "weekly_allowance": 7, "goal": "Игры"},
        {"name": "Eve", "age": 12, "weekly_allowance": 10, "goal": "Книги"},
    ]

    print(group_children_by_age_verbose(kids))

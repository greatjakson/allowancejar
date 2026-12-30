# === Stage 19: Массовое обновление ===
# Project: AllowanceJar
"""AllowanceJar - Этап 19: массовое обновление «ребёнок» по условию с предварительным просмотром."""


class Child:
    def __init__(self, name, age, weekly_amount, goal):
        self.name = name
        self.age = age
        self.weekly_amount = weekly_amount
        self.goal = goal

    def preview_change(self, field, old_value, new_value):
        return f"  {self.name}: {field} изменится с {old_value} на {new_value}"

    def preview_no_change(self, field, current_value):
        return f"  {self.name}: {field} останется {current_value}"


def preview_bulk_update(children, field, predicate, new_value):
    print(f"Предварительный просмотр обновлений для поля '{field}'")
    print(f"Значение будет изменено на: {new_value}")
    print("===========================================")
    affected = []
    for child in children:
        if predicate(child):
            print(child.preview_change(field, getattr(child, field), new_value))
            affected.append(child)
        else:
            print(child.preview_no_change(field, getattr(child, field)))
    print("===========================================")
    print(f"Затронутых детей: {len(affected)}")
    return affected


def apply_bulk_update(children, field, predicate, new_value):
    for child in children:
        if predicate(child):
            setattr(child, field, new_value)
    return len(children) - sum(1 for child in children if not predicate(child))


def main():
    kids = [
        Child("Аня", 8, 500, "Скоро в школу"),
        Child("Миша", 10, 700, "Велосипед"),
        Child("Даша", 6, 300, "Куклы"),
        Child("Олег", 12, 900, "Консоль"),
    ]

    print("Сценарий 1: поднять недельную сумму у детей младше 10 лет")
    affected = preview_bulk_update(kids, "weekly_amount", lambda c: c.age < 10, 600)
    applied = apply_bulk_update(kids, "weekly_amount", lambda c: c.age < 10, 600)
    print(f"Применено изменений: {applied}\n")

    print("Сценарий 2: увеличить цель у детей с недельной суммой от 700")
    affected = preview_bulk_update(
        kids, "goal", lambda c: c.weekly_amount >= 700, "Большая цель"
    )
    apply_bulk_update(kids, "goal", lambda c: c.weekly_amount >= 700, "Большая цель")
    print("Обновление применено")


if __name__ == "__main__":
    main()

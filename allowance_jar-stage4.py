# === Stage 4: Редактирование записей ===
# Project: AllowanceJar
ALLOWED_CHILD_FIELDS = ("name", "age", "weekly_allowance", "goal")


def edit_child(child_id, updates):
    for field in updates:
        if field not in ALLOWED_CHILD_FIELDS:
            raise ValueError(
                f"Поле '{field}' недоступно для редактирования ребёнка"
            )
    return updates

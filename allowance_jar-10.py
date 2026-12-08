# === Stage 10: Сортировка записей ===
# Project: AllowanceJar
from datetime import datetime


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.fromisoformat(value)
    return value


def sort_children(children, key="name", reverse=False):
    children = list(children)

    if key == "name":
        children.sort(key=lambda child: child["name"].lower(), reverse=reverse)
    elif key == "created_at":
        children.sort(
            key=lambda child: _parse_date(child.get("created_at")),
            reverse=reverse,
        )
    else:
        raise ValueError(f"Неизвестный ключ сортировки: {key!r}")

    return children


def sort_operations(operations, key="date", reverse=False):
    operations = list(operations)

    if key == "date":
        operations.sort(
            key=lambda op: _parse_date(op.get("date")),
            reverse=reverse,
        )
    else:
        raise ValueError(f"Неизвестный ключ сортировки: {key!r}")

    return operations

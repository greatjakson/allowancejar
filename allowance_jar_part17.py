# === Stage 17: Поиск дубликатов ===
# Project: AllowanceJar
import re


def normalize_name(name):
    if not name:
        return ""
    tokens = re.split(r"[\s\-_\.]+", name.strip())
    tokens = [token for token in tokens if token]
    return "-".join(token.lower() for token in tokens)


def normalize_age(age):
    if age is None:
        return None
    return str(int(age))


def normalize_weekly_amount(amount):
    if amount is None:
        return None
    return str(int(round(float(amount))))


def normalize_goal(goal):
    if goal is None:
        return ""
    tokens = re.split(r"[,\s\-_\.]+", str(goal).strip())
    tokens = [token for token in tokens if token]
    return "-".join(token.lower() for token in tokens)


def normalize_child(child):
    return (
        normalize_name(getattr(child, "name", None)),
        normalize_age(getattr(child, "age", None)),
        normalize_weekly_amount(getattr(child, "weekly_amount", None)),
        normalize_goal(getattr(child, "goal", None)),
    )


def find_duplicate_children(children):
    seen = {}
    duplicates = []
    for child in children:
        key = normalize_child(child)
        if key and key in seen:
            duplicates.append(child)
        else:
            seen[key] = child
    return duplicates

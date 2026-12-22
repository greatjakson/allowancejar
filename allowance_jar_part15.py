# === Stage 15: Постраничный вывод ===
# Project: AllowanceJar
from math import ceil


def page_size_default(count, default=20):
    return default


def total_pages(count, size):
    if size <= 0:
        raise ValueError("Размер страницы должен быть положительным")
    return max(1, ceil(count / size))


def validate_page_number(page, total):
    if page < 1:
        raise ValueError("Номер страницы не может быть меньше 1")
    if page > total:
        raise ValueError("Номер страницы превышает доступное количество")
    return page


def paginate(children, page, size):
    if size <= 0:
        raise ValueError("Размер страницы должен быть положительным")
    total = len(children)
    total_pages = total_pages(total, size)
    page = validate_page_number(page, total_pages)
    start = (page - 1) * size
    end = start + size
    return children[start:end], page, total_pages


def render_pagination(page, total_pages):
    if total_pages <= 1:
        return ""
    parts = []
    parts.append(f"Страница {page} из {total_pages}")
    return " ".join(parts)

# === Stage 11: Текстовый поиск ===
# Project: AllowanceJar
def highlight_text(text, pattern):
    """Подсвечивает все вхождения pattern в text с учётом регистра."""
    result = []
    start = 0
    lower_text = text.lower()
    lower_pattern = pattern.lower()
    while True:
        index = lower_text.find(lower_pattern, start)
        if index == -1:
            result.append(text[start:])
            break
        result.append(text[start:index])
        result.append('\033[1m' + text[index:index + len(pattern)] + '\033[0m')
        start = index + len(pattern)
    return ''.join(result)


def find_child_by_text(children, query):
    """Ищет ребёнка по текстовым полям без учёта регистра.

    children — список объектов с полями name и goal.
    query — строка поиска.
    Возвращает первый совпавший объект или None.
    """
    query = query.strip().lower()
    if not query:
        return None
    for child in children:
        for field in ('name', 'goal'):
            value = getattr(child, field, '')
            if query in value.lower():
                return child
    return None


def render_child(child):
    """Форматирует ребёнка для текстового вывода."""
    return (
        f'  {child.name} (возраст {child.age}, '
        f'сумма в неделю: {child.weekly_amount}, '
        f'цель: {child.goal})'
    )


def search_children(children, query):
    """Выводит список детей, совпадающих с query, с подсветкой.

    Если совпадений нет, выводит сообщение.
    """
    found = [child for child in children if find_child_by_text([child], query)]
    if not found:
        print('Ничего не найдено.')
        return
    for child in found:
        for field in ('name', 'goal'):
            value = getattr(child, field, '')
            lowered = value.lower()
            if query in lowered:
                value = highlight_text(value, query)
        print(render_child(child))
        print(f'  имя: {value}')

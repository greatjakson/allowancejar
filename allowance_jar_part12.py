# === Stage 12: Поиск по нескольким словам ===
# Project: AllowanceJar
def find_child(children, query):
    query = query.strip()
    if not query:
        return []
    terms = query.split()
    positive = []
    negative = []
    for term in terms:
        if term.startswith('-'):
            negative.append(term[1:].strip())
        else:
            positive.append(term.strip())
    results = []
    for child in children:
        haystack = ' '.join([child.name, str(child.age), str(child.weekly_amount), child.goal])
        if not positive:
            if not any(term in haystack for term in negative):
                results.append(child)
        else:
            if all(term in haystack for term in positive) and not any(term in haystack for term in negative):
                results.append(child)
    return results

class Child:
    def __init__(self, name, age, weekly_amount, goal):
        self.name = name
        self.age = age
        self.weekly_amount = weekly_amount
        self.goal = goal

children = [
    Child('Аня', 8, 500, 'Мечта'),
    Child('Боря', 10, 700, 'Велосипед'),
    Child('Вика', 7, 400, 'Книги'),
]
print(find_child(children, 'Аня'))
print(find_child(children, 'велосипед'))
print(find_child(children, 'Аня -Вика'))
print(find_child(children, 'книги -Велосипед'))
print(find_child(children, ''))

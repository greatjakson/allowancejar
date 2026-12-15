# === Stage 13: Теги ===
# Project: AllowanceJar
class Tag:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)


class Child:
    def __init__(self, name, age, weekly_amount, goal):
        self.name = name
        self.age = age
        self.weekly_amount = weekly_amount
        self.goal = goal
        self.tags = set()

    def add_tag(self, tag):
        if not isinstance(tag, Tag):
            raise TypeError("Тег должен быть объектом Tag")
        self.tags.add(tag)

    def remove_tag(self, tag):
        if not isinstance(tag, Tag):
            raise TypeError("Тег должен быть объектом Tag")
        self.tags.discard(tag)

    def has_tag(self, tag):
        if not isinstance(tag, Tag):
            raise TypeError("Тег должен быть объектом Tag")
        return tag in self.tags

    def find_by_tag(self, tag):
        if not isinstance(tag, Tag):
            raise TypeError("Тег должен быть объектом Tag")
        return [child for child in Child._all if child.has_tag(tag)]

    @classmethod
    def register(cls, child):
        Child._all.append(child)

    @classmethod
    def _all(cls):
        return cls.__dict__.get("_all", []) if hasattr(cls, "_all") else []

# === Stage 20: Избранное ===
# Project: AllowanceJar
class FavoriteMixin:
    def __init__(self, is_favorite=False):
        self._is_favorite = is_favorite

    def mark_favorite(self):
        self._is_favorite = True

    def unmark_favorite(self):
        self._is_favorite = False

    def is_favorite(self):
        return self._is_favorite


class Child(FavoriteMixin):
    def __init__(self, name, age, weekly_allowance, goal):
        super().__init__()
        self.name = name
        self.age = age
        self.weekly_allowance = weekly_allowance
        self.goal = goal

    def get_favorite_children(self):
        return [c for c in CHILDREN if c.is_favorite()]


CHILDREN = []

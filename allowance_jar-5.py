# === Stage 5: Удаление и восстановление ===
# Project: AllowanceJar
from datetime import datetime


class SoftDeleteError(Exception):
    pass


class Child:
    def __init__(self, name, age, weekly_allowance, goal):
        self.name = name
        self.age = age
        self.weekly_allowance = weekly_allowance
        self.goal = goal
        self.deleted_at = None
        self.deleted_by = None

    @property
    def is_deleted(self):
        return self.deleted_at is not None

    def delete(self, reason):
        if self.is_deleted:
            raise SoftDeleteError(f"{self.name} уже удалён")
        self.deleted_at = datetime.now()
        self.deleted_by = reason

    def restore(self):
        if not self.is_deleted:
            raise SoftDeleteError(f"{self.name} не был удалён")
        self.deleted_at = None
        self.deleted_by = None

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "weekly_allowance": self.weekly_allowance,
            "goal": self.goal,
            "deleted_at": self.deleted_at.isoformat() if self.deleted_at else None,
        }

    def __repr__(self):
        status = "удалён" if self.is_deleted else "активен"
        return f"<Child {self.name}, {status}>"


class ChildRegistry:
    def __init__(self):
        self._children = {}
        self._trash = {}

    def add(self, child):
        self._children[child.name] = child

    def get(self, name):
        return self._children.get(name)

    def remove(self, name, reason):
        child = self._children.pop(name, None)
        if child is not None:
            child.delete(reason)
            self._trash[child.name] = child
        return child

    def restore(self, name):
        child = self._trash.pop(name, None)
        if child is not None:
            child.restore()
            self._children[child.name] = child
        return child

    def list_active(self):
        return [c for c in self._children.values() if not c.is_deleted]

    def list_trash(self):
        return [c for c in self._trash.values() if not c.is_deleted]

    def clear_trash(self, name):
        child = self._trash.pop(name, None)
        if child is not None:
            child.deleted_at = datetime.now()
            child.deleted_by = "очистка корзины"
        return child

    def count(self):
        return len(self._children)

    def count_trash(self):
        return len(self._trash)

# === Stage 6: Связанная сущность ===
# Project: AllowanceJar
import datetime


ALLOWANCE_ID = "allowance"
SAVING_ID = "saving"
SPENDING_ID = "spending"


class Operation:
    def __init__(self, kind, amount, comment, date=None):
        if kind not in (ALLOWANCE_ID, SAVING_ID, SPENDING_ID):
            raise ValueError("Неизвестный тип операции: %r" % kind)
        if amount is None or amount <= 0:
            raise ValueError("Сумма операции должна быть положительной")
        self.kind = kind
        self.amount = amount
        self.comment = comment
        self.date = date or datetime.date.today()

    def __repr__(self):
        return ("Operation(%s, %d, %r, %s)" % (self.kind, self.amount,
                self.comment, self.date))

    def __eq__(self, other):
        return (isinstance(other, Operation) and self.kind == other.kind and
                self.amount == other.amount and self.comment == other.comment and
                self.date == other.date)

    def __hash__(self):
        return hash((self.kind, self.amount, self.comment, self.date))


def add_operation(child_id, operation):
    return (child_id, operation)


def operation_by_kind(operations, kind):
    return [op for op in operations if op.kind == kind]


def total_of_kind(operations, kind):
    return sum(op.amount for op in operations if op.kind == kind)

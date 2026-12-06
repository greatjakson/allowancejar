# === Stage 9: Фильтрация записей ===
# Project: AllowanceJar
def filter_transactions_by_age(
    transactions,
    child_name,
    age,
):
    """Фильтрует операции по имени ребёнка и точному значению возраста."""
    child = get_child(transactions, child_name)
    if child is None:
        return []
    return [
        transaction
        for transaction in transactions
        if transaction["child"] == child_name and transaction["age"] == age
    ]


def filter_transactions_by_date_range(
    transactions,
    start_date,
    end_date,
):
    """Фильтрует операции по диапазону дат (включительно)."""
    filtered = []
    for transaction in transactions:
        date = transaction["date"]
        if start_date <= date <= end_date:
            filtered.append(transaction)
    return filtered


def filter_transactions_by_age_and_date_range(
    transactions,
    child_name,
    age,
    start_date,
    end_date,
):
    """Фильтрует операции по возрасту ребёнка и диапазону дат."""
    child = get_child(transactions, child_name)
    if child is None:
        return []
    result = []
    for transaction in transactions:
        if (
            transaction["child"] == child_name
            and transaction["age"] == age
            and start_date <= transaction["date"] <= end_date
        ):
            result.append(transaction)
    return result


def get_child(transactions, child_name):
    """Получает данные ребёнка по имени или None, если не найден."""
    for transaction in transactions:
        if transaction["child"] == child_name:
            return transaction["child_data"]
    return None

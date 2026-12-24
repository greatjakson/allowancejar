# === Stage 16: Быстрые фильтры ===
# Project: AllowanceJar
from datetime import date, timedelta

WEEK_START = date.weekday() == 0


def _get_today(records):
    today = date.today()
    return [r for r in records if r["date"] == today]


def _get_this_week(records, today=None):
    if today is None:
        today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    return [r for r in records if week_start <= r["date"] <= week_end]


def _get_overdue(records, due_date=None):
    if due_date is None:
        due_date = date.today()
    return [r for r in records if r["due_date"] and r["due_date"] < due_date]


def get_records_by_filters(records, filters=None):
    result = list(records)
    if filters:
        if filters.get("today"):
            result = _get_today(result)
        if filters.get("this_week"):
            result = _get_this_week(result)
        if filters.get("overdue"):
            result = _get_overdue(result)
    return result

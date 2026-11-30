# === Stage 7: Связи между сущностями ===
# Project: AllowanceJar
import sqlite3
from typing import List, Optional

ALLOWANCE_JAR_DB = "allowance_jar.db"


class IntegrityError(Exception):
    pass


def get_child_operations(
    child_id: int,
    db_path: str = ALLOWANCE_JAR_DB,
) -> List[dict]:
    conn = sqlite3.connect(db_path)
    try:
        return _fetch_operations(conn, child_id)
    finally:
        conn.close()


def _fetch_operations(conn: sqlite3.Connection, child_id: int) -> List[dict]:
    cursor = conn.execute(
        """
        SELECT op.id, op.child_id, op.type, op.amount, op.description, op.date
        FROM operations AS op
        WHERE op.child_id = ?
        ORDER BY op.date ASC, op.id ASC
        """,
        (child_id,),
    )
    return [
        {
            "id": row[0],
            "child_id": row[1],
            "type": row[2],
            "amount": row[3],
            "description": row[4],
            "date": row[5],
        }
        for row in cursor.fetchall()
    ]


def verify_child_exists(conn: sqlite3.Connection, child_id: int) -> None:
    cursor = conn.execute(
        """
        SELECT id, name
        FROM children
        WHERE id = ?
        """,
        (child_id,),
    )
    row = cursor.fetchone()
    if row is None:
        raise IntegrityError(f"ребёнок с id {child_id} не найден")
    if len(row) < 2:
        raise IntegrityError(
            f"нарушение структуры таблицы children для id {child_id}"
        )


def verify_child_owns_operations(conn: sqlite3.Connection, child_id: int) -> None:
    cursor = conn.execute(
        """
        SELECT COUNT(*) AS cnt
        FROM operations
        WHERE child_id = ?
        """,
        (child_id,),
    )
    row = cursor.fetchone()
    if row is None:
        raise IntegrityError(
            f"нарушение структуры таблицы operations для child_id {child_id}"
        )
    if not row[0]:
        raise IntegrityError(
            f"у ребёнка с id {child_id} отсутствуют операции"
        )


def get_child_operations_safe(child_id: int, db_path: str = ALLOWANCE_JAR_DB):
    conn = sqlite3.connect(db_path)
    try:
        verify_child_exists(conn, child_id)
        verify_child_owns_operations(conn, child_id)
        return _fetch_operations(conn, child_id)
    finally:
        conn.close()

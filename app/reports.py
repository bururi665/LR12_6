from pathlib import Path

from sqlalchemy import text
from sqlalchemy.orm import Session

SQL = (Path(__file__).parent / "reports.sql").read_text(encoding="utf-8")


def run_report(db: Session) -> list[dict]:
    """Клиенты с максимальной суммой выигранных сделок. Параметры только через bind-переменные (без SQL-инъекций)."""
    params = {}
    return [dict(r._mapping) for r in db.execute(text(SQL), params)]

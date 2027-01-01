import sqlite3
from datetime import datetime

from persona_bench.engine.models.model_card import ModelCard
from persona_bench.engine.sessions import Session, SessionCard


def insert_model(conn: sqlite3.Connection, model: ModelCard) -> None:
    conn.execute(
        """
        INSERT INTO models (id, name, size, type)
        VALUES (?, ?, ?, ?)
        ON CONFLICT DO NOTHING
        """,
        (model.id, model.name, model.size, model.type)
    )

def select_models(conn: sqlite3.Connection) -> list[ModelCard]:
    rows = conn.execute("SELECT id, name, size, type FROM models ORDER BY size, id").fetchall()
    return [ModelCard(**row) for row in rows]

def insert_session(conn: sqlite3.Connection, session: SessionCard) -> None:
    conn.execute(
        """
        INSERT INTO sessions (model_id)
        VALUES (?)
        ON CONFLICT DO NOTHING
        """,
        (session.model_id,)
    )

def select_session(conn: sqlite3.Connection, session_id: int) -> Session:
    row = conn.execute("SELECT id, model_id, created_at FROM sessions WHERE id = ?", (session_id,) ).fetchone()
    return Session(
        id=row["id"],
        model_id=row["model_id"],
        created_at=datetime.fromisoformat(row["created_at"])
    )

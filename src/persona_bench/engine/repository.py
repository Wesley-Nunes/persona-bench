import sqlite3

from persona_bench.engine.models import ModelCard


def insert_model(conn: sqlite3.Connection, model: ModelCard) -> None:
    """Add a model. Internal to the engine for now; used only by seeding."""
    conn.execute(
        """
        INSERT INTO models (id, name, size)
        VALUES (?, ?, ?)
        ON CONFLICT DO NOTHING
        """,
        (model.id, model.name, model.size)
    )

def select_models(conn: sqlite3.Connection) -> list[ModelCard]:
    rows = conn.execute("SELECT id, name, size FROM models ORDER BY size").fetchall()
    return [ModelCard(**row) for row in rows]

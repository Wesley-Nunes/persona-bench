import sqlite3

from persona_bench.engine.models import ModelCard


def add_model(conn: sqlite3.Connection, id: str, name: str, size: float) -> None:
    """Add a model. Internal to the engine for now; used only by seeding."""
    conn.execute(
        """
        INSERT INTO models (id, name, size)
        VALUES (?, ?, ?)
        ON CONFLICT DO NOTHING
        """,
        (id, name, size)
    )

def get_model_list(conn: sqlite3.Connection) -> list[ModelCard]:
    rows = conn.execute("SELECT id, name, size FROM models ORDER BY size").fetchall()
    return [ModelCard(**row) for row in rows]

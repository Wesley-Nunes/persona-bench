import logging
import os
import sqlite3
from collections.abc import Iterator
from contextlib import closing, contextmanager
from importlib.resources import files
from pathlib import Path

logger = logging.getLogger(__name__)

def get_db_path() -> Path:
    db_default_path = "database/persona_bench.db"
    user_provided_path = os.getenv("PERSONA_BENCH_DB")

    if not user_provided_path:
        logger.info("No database path given, using default path: %s", db_default_path)

    path = Path(user_provided_path or db_default_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    return path


def _connect() -> sqlite3.Connection:
    path = get_db_path()
    conn = sqlite3.connect(path, autocommit=True)

    conn.execute("PRAGMA foreign_keys = ON")
    conn.autocommit = False
    conn.row_factory = sqlite3.Row

    return conn

def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(files(__package__).joinpath("schema.sql").read_text(encoding="utf-8"))

@contextmanager
def database() -> Iterator[sqlite3.Connection]:
    try:
        with closing(_connect()) as conn, conn:
            yield conn
    except sqlite3.Error as e:
        raise sqlite3.DatabaseError(f"Database operation failed: {e}") from e

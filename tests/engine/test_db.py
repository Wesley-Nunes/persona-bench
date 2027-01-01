import logging
import sqlite3
from pathlib import Path

import pytest

from persona_bench.engine.db import _connect, database, get_db_path, init_db


def test_logs_default_path(caplog):
    with caplog.at_level(logging.INFO):
        path = get_db_path()

    assert path == Path("database/persona_bench.db")
    assert path.parent.is_dir()
    assert "using default path: database/persona_bench.db" in caplog.text

@pytest.mark.usefixtures("db_env")
def test_uses_user_path_without_logging(caplog):
    with caplog.at_level(logging.INFO):
       path = get_db_path()

    assert path.parent.is_dir()
    assert "using default path" not in caplog.text

@pytest.mark.usefixtures("db_env")
def test__connection_is_established():
    conn = _connect()

    assert isinstance(conn, sqlite3.Connection)

@pytest.mark.usefixtures("db_env")
def test_closed__connection_cannot_be_used():
    conn = _connect()
    conn.close()

    with pytest.raises(sqlite3.ProgrammingError):
        conn.execute("SELECT 1")

@pytest.mark.usefixtures("db_env")
def test_db_initialization():
    with database() as conn: 
        init_db(conn)

        columns = [row[1] for row in conn.execute("PRAGMA table_info(models)")]

        assert columns == ["id", "name", "size", "type"]


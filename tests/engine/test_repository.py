import pytest

from persona_bench.engine.db import database, init_db
from persona_bench.engine.repository import _add_model


@pytest.mark.usefixtures("db_env")
def test_db_initialization():
    with database() as conn: 
        init_db(conn)

        _add_model(conn, "m1", "first", 1.5)
        _add_model(conn, "m1", "second", 2.0)

        rows = conn.execute("SELECT id, name, size FROM models").fetchall()
        assert [tuple(row) for row in rows] == [("m1", "first", 1.5)]

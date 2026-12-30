import pytest

from persona_bench.engine.db import database, init_db
from persona_bench.engine.repository import get_model_list
from persona_bench.engine.seed import seed_db


@pytest.mark.usefixtures("db_env")
def test_seed_inserts_all_models(expected_models):
    with database() as conn: 
        init_db(conn)
        seed_db(conn)

        models = get_model_list(conn)
        assert models == expected_models


@pytest.mark.usefixtures("db_env")
def test_seed_is_idempotent(expected_models):
    with database() as conn: 
        init_db(conn)
        seed_db(conn)
        seed_db(conn)
        seed_db(conn)

        models = get_model_list(conn)
        assert models == expected_models


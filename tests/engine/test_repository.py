import pytest

from persona_bench.engine.db import database, init_db
from persona_bench.engine.models import ModelCard
from persona_bench.engine.repository import (
    add_model,
    get_model_list,
)


@pytest.mark.usefixtures("db_env")
def test_add_model():
    expected_models = [
        ModelCard(id="m1", name="first", size=1.5),
    ]
    with database() as conn: 
        init_db(conn)

        add_model(conn, ModelCard(id="m1", name="first", size=1.5))
        add_model(conn, ModelCard(id="m1", name="first", size=2.0))

        models = get_model_list(conn)

        assert models == expected_models

@pytest.mark.usefixtures("db_env")
def test_get_model_list():
    expected_models = [
        ModelCard(id="m1", name="first", size=1.5),
        ModelCard(id="m2", name="second", size=2.0),
        ModelCard(id="m3", name="third", size=4.0),
    ]

    with database() as conn: 
        init_db(conn)

        add_model(conn, ModelCard(id="m1", name="first", size=1.5))
        add_model(conn, ModelCard(id="m2", name="second", size=2.0))
        add_model(conn, ModelCard(id="m3", name="third", size=4.0))

        models = get_model_list(conn)

        assert models == expected_models



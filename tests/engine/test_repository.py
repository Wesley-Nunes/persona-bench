import sqlite3
from datetime import datetime

import pytest

from persona_bench.engine.db import database, init_db
from persona_bench.engine.models.model_card import ModelCard
from persona_bench.engine.repository import (
    insert_model,
    insert_session,
    select_models,
    select_session,
)
from persona_bench.engine.seed import seed_db
from persona_bench.engine.sessions import SessionCard


@pytest.mark.usefixtures("db_env")
def test_insert_model():
    expected_models = [
        ModelCard(id="m1", name="first", size=1.5, type="causal"),
    ]
    with database() as conn: 
        init_db(conn)

        insert_model(conn, ModelCard(id="m1", name="first", size=1.5, type="causal"))
        insert_model(conn, ModelCard(id="m1", name="first", size=2.0, type="causal"))

        models = select_models(conn)

        assert models == expected_models

@pytest.mark.usefixtures("db_env")
def test_select_models():
    expected_models = [
        ModelCard(id="m1", name="first", size=1.5, type="causal"),
        ModelCard(id="m2", name="second", size=2.0, type="causal"),
        ModelCard(id="m3", name="third", size=4.0, type="causal"),
    ]

    with database() as conn: 
        init_db(conn)

        insert_model(conn, ModelCard(id="m1", name="first", size=1.5, type="causal"))
        insert_model(conn, ModelCard(id="m2", name="second", size=2.0, type="causal"))
        insert_model(conn, ModelCard(id="m3", name="third", size=4.0, type="causal"))

        models = select_models(conn)

        assert models == expected_models

@pytest.mark.usefixtures("db_env")
def test_insert_session_one_model():
    model_id = "Qwen/Qwen3-0.6B"
    session_id = 1

    expected_session_id = session_id
    expected_model_id = model_id
    with database() as conn: 
        init_db(conn)
        seed_db(conn)

        insert_session(conn, SessionCard(model_id=model_id))

        session = select_session(conn, session_id)

        assert session.id == expected_session_id
        assert session.model_id == expected_model_id
        assert session.created_at <= datetime.now()

@pytest.mark.usefixtures("db_env")
def test_insert_session_another_model():
    model_id = "microsoft/Phi-4-mini-instruct"
    session_id = 1

    expected_session_id = session_id
    expected_model_id = model_id
    with database() as conn: 
        init_db(conn)
        seed_db(conn)

        insert_session(conn, SessionCard(model_id=model_id))

        session = select_session(conn, session_id)

        assert session.id == expected_session_id
        assert session.model_id == expected_model_id
        assert session.created_at <= datetime.now()

@pytest.mark.usefixtures("db_env")
def test_insert_session_invalid_model_id_raises():
    model_id = "lorem/beta/Drop"

    with database() as conn: 
        init_db(conn)
        seed_db(conn)

        with pytest.raises(sqlite3.IntegrityError):
            insert_session(conn, SessionCard(model_id=model_id))

@pytest.mark.usefixtures("db_env")
def test_select_session_invalid_session_id_raises():
    invalid_session_id = 999_999

    with database() as conn:
        init_db(conn)
        seed_db(conn)

        with pytest.raises(TypeError):
            select_session(conn, invalid_session_id)

from dataclasses import asdict
from functools import cache

from persona_bench.engine.db import database, init_db
from persona_bench.engine.models.base_model import BaseModel
from persona_bench.engine.models.model_card import NumberedModelCard
from persona_bench.engine.models.model_factory import ModelFactory
from persona_bench.engine.models.model_validator import model_id_adapter
from persona_bench.engine.repository import insert_session, select_models
from persona_bench.engine.seed import seed_db
from persona_bench.engine.sessions import SessionCard


def _validate_model_id(model_id: str) -> None:
    known_ids = {model.id for model in get_models()}
    model_id_adapter.validate_python(
        model_id, context={"known_ids": known_ids}
    )

@cache
def get_models() -> list[NumberedModelCard]:
    with database() as conn:
        models = select_models(conn)
        return [
            NumberedModelCard(**asdict(model), number=i)
            for i, model in enumerate(models, start=1)
        ]

@cache
def get_model(model_id: str) -> BaseModel:
    _validate_model_id(model_id)
    model_card = next(model for model in get_models() if model.id == model_id)
    model = ModelFactory.create(model_card)

    return model


def set_model(model_id: str) -> None:
    _validate_model_id(model_id)

    with database() as conn:
        insert_session(conn, SessionCard(model_id=model_id))


def setup() -> None:
    print("Initializing...")

    with database() as conn:
        init_db(conn)
        seed_db(conn) 

    print("Done!")

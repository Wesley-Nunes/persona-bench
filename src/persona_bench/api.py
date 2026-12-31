import logging
import sqlite3
from dataclasses import asdict
from functools import cache

from persona_bench.engine.db import database, init_db
from persona_bench.engine.models import NumberedModelCard
from persona_bench.engine.repository import select_models
from persona_bench.engine.seed import seed_db

logger = logging.getLogger(__name__)

@cache
def get_models() -> list[NumberedModelCard]:
    try:
        with database() as conn:
            models = select_models(conn)
            return [
                NumberedModelCard(**asdict(model), number=i)
                for i, model in enumerate(models, start=1)
            ]
    except sqlite3.Error:
        logger.exception("get_models | Database error")
        raise SystemExit(1)

def set_model(model_id: str) -> None:
    pass

def setup() -> None:
    try:
        with database() as conn:
            init_db(conn)
            seed_db(conn) 
    except sqlite3.Error:
        logger.exception("setup | Database error")
        raise SystemExit(1)

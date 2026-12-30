import logging
import sqlite3

from persona_bench.engine.db import database, init_db
from persona_bench.engine.models import ModelCard
from persona_bench.engine.repository import get_model_list
from persona_bench.engine.seed import seed_db

logger = logging.getLogger(__name__)

def query_models() -> list[ModelCard]:
    try:
        with database() as conn:
            models: list[ModelCard] = get_model_list(conn)
            return models
    except sqlite3.Error:
        logger.exception("query_models | Database error")
        raise SystemExit(1)

def setup() -> None:
    try:
        with database() as conn:
            init_db(conn)
            seed_db(conn) 
    except sqlite3.Error:
        logger.exception("setup | Database error")
        raise SystemExit(1)

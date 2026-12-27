import pytest

from persona_bench.engine.db import database, init_db
from persona_bench.engine.seed import db_seed

EXPECTED_MODELS: list[tuple[str, str, float]] = [
    ("Qwen/Qwen3-0.6B", "Qwen3 0.6B", 0.6),
    ("openbmb/MiniCPM5-1B", "MiniCPM5 1B", 1.0),
    ("TinyLlama/TinyLlama-1.1B-Chat-v1.0", "TinyLlama 1.1B", 1.1),
    ("Qwen/Qwen3-1.7B", "Qwen3 1.7B", 1.7),
    ("google/gemma-4-E2B-it", "Gemma 4 E2B", 2.3),
    ("ibm-granite/granite-4.2-3b", "Granite 4.2 3B", 3.0),
    ("HuggingFaceTB/SmolLM3-3B", "SmolLM3 3B", 3.0),
    ("mistralai/Ministral-3-3B-Instruct-2512", "Ministral 3 3B", 3.0),
    ("microsoft/Phi-4-mini-instruct", "Phi-4 Mini", 3.8),
    ("Qwen/Qwen3-4B-Instruct-2507", "Qwen3 4B", 4.0),
    ("Qwen/Qwen3.5-4B", "Qwen3.5 4B", 4.0),
    ("allenai/OLMoE-1B-7B-0125-Instruct", "OLMoE 1B-7B", 7.0),
    ("FuseAI/FuseChat-7B-VaRM", "FuseChat 7B", 7.0),
    ("Qwen/Qwen2.5-7B-Instruct", "Qwen2.5 7B", 7.0),
    ("allenai/Olmo-3-7B-Instruct", "OLMo 3 7B", 7.0),
]

@pytest.mark.usefixtures("db_env")
def test_seed_inserts_all_models():
    with database() as conn: 
        init_db(conn)
        db_seed(conn)

        rows = conn.execute("SELECT id, name, size FROM models").fetchall()
        assert [tuple(row) for row in rows] == EXPECTED_MODELS


@pytest.mark.usefixtures("db_env")
def test_seed_is_idempotent():
    with database() as conn: 
        init_db(conn)
        db_seed(conn)
        db_seed(conn)
        db_seed(conn)

        rows = conn.execute("SELECT id, name, size FROM models").fetchall()
        assert [tuple(row) for row in rows] == EXPECTED_MODELS


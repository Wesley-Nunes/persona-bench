import sqlite3

from persona_bench.engine.models import ModelCard
from persona_bench.engine.repository import insert_model

# (Hugging Face model id, display name, size in billions of parameters)
MODELS: list[ModelCard] = [
    ModelCard(id="Qwen/Qwen3-0.6B", name="Qwen3 0.6B", size=0.6),
    ModelCard(id="openbmb/MiniCPM5-1B", name="MiniCPM5 1B", size=1.0),
    ModelCard(id="TinyLlama/TinyLlama-1.1B-Chat-v1.0", name="TinyLlama 1.1B", size=1.1),
    ModelCard(id="Qwen/Qwen3-1.7B", name="Qwen3 1.7B", size=1.7),
    ModelCard(id="google/gemma-4-E2B-it", name="Gemma 4 E2B", size=2.3),
    ModelCard(id="ibm-granite/granite-4.2-3b", name="Granite 4.2 3B", size=3.0),
    ModelCard(id="HuggingFaceTB/SmolLM3-3B", name="SmolLM3 3B", size=3.0),
    ModelCard(id="mistralai/Ministral-3-3B-Instruct-2512", name="Ministral 3 3B", size=3.0),
    ModelCard(id="microsoft/Phi-4-mini-instruct", name="Phi-4 Mini", size=3.8),
    ModelCard(id="Qwen/Qwen3-4B-Instruct-2507", name="Qwen3 4B", size=4.0),
    ModelCard(id="Qwen/Qwen3.5-4B", name="Qwen3.5 4B", size=4.0),
    ModelCard(id="allenai/OLMoE-1B-7B-0125-Instruct", name="OLMoE 1B-7B", size=7.0),
    ModelCard(id="FuseAI/FuseChat-7B-VaRM", name="FuseChat 7B", size=7.0),
    ModelCard(id="Qwen/Qwen2.5-7B-Instruct", name="Qwen2.5 7B", size=7.0),
    ModelCard(id="allenai/Olmo-3-7B-Instruct", name="OLMo 3 7B", size=7.0),
]


def seed_db(conn: sqlite3.Connection) -> None:
    with conn:
        for model in MODELS:
            insert_model(conn, model)



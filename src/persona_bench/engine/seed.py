import sqlite3

from persona_bench.engine.models.model_card import ModelCard
from persona_bench.engine.repository import insert_model

MODELS: list[ModelCard] = [
    ModelCard(
        id="Qwen/Qwen3-0.6B", name="Qwen3 0.6B", size=0.6, type="causal"
    ),
    ModelCard(
        id="openbmb/MiniCPM5-1B", name="MiniCPM5 1B", size=1.0, type="causal"
    ),
    ModelCard(
        id="TinyLlama/TinyLlama-1.1B-Chat-v1.0", name="TinyLlama 1.1B", size=1.1, type="causal"
    ),
    ModelCard(
        id="Qwen/Qwen3-1.7B", name="Qwen3 1.7B", size=1.7, type="causal"
    ),
    ModelCard(
        id="google/gemma-4-E2B-it", name="Gemma 4 E2B", size=2.3, type="multimodal"
    ),
    ModelCard(
        id="HuggingFaceTB/SmolLM3-3B", name="SmolLM3 3B", size=3.0, type="causal"
    ),
    ModelCard(
        id="ibm-granite/granite-4.2-3b", name="Granite 4.2 3B", size=3.0, type="causal"
    ),
    ModelCard(
        id="mistralai/Ministral-3-3B-Reasoning-2512", name="Ministral 3 3B", size=3.0, type="mistral3"
    ),
    ModelCard(
        id="microsoft/Phi-4-mini-instruct", name="Phi-4 Mini", size=3.8, type="causal"
    ),
    ModelCard(
        id="Qwen/Qwen3-4B-Instruct-2507", name="Qwen3 4B", size=4.0, type="causal"
    ),
    ModelCard(
        id="Qwen/Qwen3.5-4B", name="Qwen3.5 4B", size=4.0, type="multimodal"
    ),
    ModelCard(
        id="FuseAI/FuseChat-7B-VaRM", name="FuseChat 7B", size=7.0, type="causal"
    ),
    ModelCard(
        id="Qwen/Qwen2.5-7B-Instruct", name="Qwen2.5 7B", size=7.0, type="causal"
    ),
    ModelCard(
        id="allenai/OLMoE-1B-7B-0125-Instruct", name="OLMoE 1B-7B", size=7.0, type="causal"
    ),
    ModelCard(
        id="allenai/Olmo-3-7B-Instruct", name="OLMo 3 7B", size=7.0, type="causal"
    ),
]


def seed_db(conn: sqlite3.Connection) -> None:
    with conn:
        for model in MODELS:
            insert_model(conn, model)



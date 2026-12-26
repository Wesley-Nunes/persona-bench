import re
from unittest.mock import patch

from persona_bench.adapters.cli import show_model_list


def test_query_models_call():
    with patch("persona_bench.adapters.cli.query_models") as mock_query:
        show_model_list()

        mock_query.assert_called_once()

def test_list_shows_models(run):
    expected_models = [
        "Qwen3 0.6B",
        "MiniCPM5 1B",
        "TinyLlama 1.1B",
        "Qwen3 1.7B",
        "Gemma 4 E2B",
        "Granite 4.2 3B",
        "SmolLM3 3B",
        "Ministral 3 3B",
        "Phi-4 Mini",
        "Qwen3 4B",
        "Qwen3.5 4B",
        "OLMoE 1B-7B",
        "FuseChat 7B",
        "Qwen2.5 7B",
        "OLMo 3 7B",
    ]
    expected_model_ids = [
        "Qwen/Qwen3-0.6B",
        "openbmb/MiniCPM5-1B",
        "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        "Qwen/Qwen3-1.7B",
        "google/gemma-4-E2B-it",
        "ibm-granite/granite-4.2-3b",
        "HuggingFaceTB/SmolLM3-3B",
        "mistralai/Ministral-3-3B-Instruct-2512",
        "microsoft/Phi-4-mini-instruct",
        "Qwen/Qwen3-4B-Instruct-2507",
        "Qwen/Qwen3.5-4B",
        "allenai/OLMoE-1B-7B-0125-Instruct",
        "FuseAI/FuseChat-7B-VaRM",
        "Qwen/Qwen2.5-7B-Instruct",
        "allenai/Olmo-3-7B-Instruct",
    ]

    result = run("list")
    model_list = re.sub(r"\x1b\[[0-9;]*m", "", result.output)

    for model in expected_models:
        assert model in model_list
    for model_id in expected_model_ids:
        assert model_id in model_list
    assert "15 models" in model_list

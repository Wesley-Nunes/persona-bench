import re
from unittest.mock import patch

import pytest

from persona_bench.adapters import cli
from persona_bench.adapters.cli import select_model, show_model_list


@pytest.mark.parametrize(
    "keys, expected",
    [
        ("quit\n", []),
        ("\nquit\n", ["list"]),  # Enter defaults to list
        ("list\nquit\n", ["list"]),
        ("select\nquit\n", ["select"]),
    ],
)
def test_menu_dispatch(run, monkeypatch, keys, expected):
    calls = []
    monkeypatch.setattr(cli, "_initialize", lambda: None)
    monkeypatch.setattr(cli, "show_model_list", lambda: calls.append("list"))
    monkeypatch.setattr(cli, "prompt_model_selection", lambda: calls.append("select"))

    result = run(input=keys)

    assert result.exit_code == 0, result.output
    assert calls == expected

def test_get_models_call():
    with patch("persona_bench.adapters.cli.get_models") as get_models:
        show_model_list()

        get_models.assert_called_once()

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
        "mistralai/Ministral-3-3B-Reasoning-2512",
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

    assert result.exit_code == 0
    for model in expected_models:
        assert model in model_list

    for model_id in expected_model_ids:
        assert model_id in model_list
    assert "15 models" in model_list

def test_set_model_call():
    model_number = 1 
    with patch("persona_bench.adapters.cli.set_model") as set_model:
        select_model(model_number)

        set_model.assert_called_once()

def test_set_model_selected_qwen(run):
    model_number = "1"
    expected_model = "Qwen3 0.6B"


    result = run("select-model", model_number)
    model = re.sub(r"\x1b\[[0-9;]*m", "", result.output)

    assert result.exit_code == 0
    assert expected_model in model

def test_set_model_negative_range(run):
    result = run("select-model", "-1")
    error_message = re.sub(r"\x1b\[[0-9;]*m", "", result.output)

    assert result.exit_code == 2
    assert "No such option: -1" in error_message

def test_set_model_out_of_range(run):
    zero_result = run("select-model", "0")
    out_result = run("select-model", "33333")

    assert zero_result.exit_code == 2
    assert out_result.exit_code == 2


from unittest.mock import patch

import pytest

from persona_bench.adapters.notebook import (
    select_model,
    show_model_list,
    stringify_model_list,
)


def test_stringify_model_list():
    expected_stringified_list = """| Number | Name | Size | Model ID |
|---:|---|---:|---|
| 1 | Qwen3 0.6B | 0.6B | `Qwen/Qwen3-0.6B` |
| 2 | MiniCPM5 1B | 1.0B | `openbmb/MiniCPM5-1B` |
| 3 | TinyLlama 1.1B | 1.1B | `TinyLlama/TinyLlama-1.1B-Chat-v1.0` |
| 4 | Qwen3 1.7B | 1.7B | `Qwen/Qwen3-1.7B` |
| 5 | Gemma 4 E2B | 2.3B | `google/gemma-4-E2B-it` |
| 6 | SmolLM3 3B | 3.0B | `HuggingFaceTB/SmolLM3-3B` |
| 7 | Granite 4.2 3B | 3.0B | `ibm-granite/granite-4.2-3b` |
| 8 | Ministral 3 3B | 3.0B | `mistralai/Ministral-3-3B-Reasoning-2512` |
| 9 | Phi-4 Mini | 3.8B | `microsoft/Phi-4-mini-instruct` |
| 10 | Qwen3 4B | 4.0B | `Qwen/Qwen3-4B-Instruct-2507` |
| 11 | Qwen3.5 4B | 4.0B | `Qwen/Qwen3.5-4B` |
| 12 | FuseChat 7B | 7.0B | `FuseAI/FuseChat-7B-VaRM` |
| 13 | Qwen2.5 7B | 7.0B | `Qwen/Qwen2.5-7B-Instruct` |
| 14 | OLMoE 1B-7B | 7.0B | `allenai/OLMoE-1B-7B-0125-Instruct` |
| 15 | OLMo 3 7B | 7.0B | `allenai/Olmo-3-7B-Instruct` |"""

    stringified_list = stringify_model_list()

    assert expected_stringified_list == stringified_list



def test_notebook_correct_environment():
    with pytest.raises(RuntimeError) as exc:
        show_model_list()

    assert "This code must be executed inside a Jupyter Notebook." in str(exc.value)

@patch("persona_bench.adapters.notebook.is_notebook", return_value=True)
def test_get_models_call(mock_is_notebook):
    with patch("persona_bench.adapters.notebook.get_models") as get_models:
        show_model_list()

        get_models.assert_called_once()


@patch("persona_bench.adapters.notebook.is_notebook", return_value=True)
def test_set_model_call(mock_is_notebook):
    model_number = 1 
    with patch("persona_bench.adapters.notebook.set_model") as set_model:
        select_model(model_number)

        set_model.assert_called_once()


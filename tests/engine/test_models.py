from persona_bench.engine.models import ModelCard, get_model_list

expected_models = [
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

def test_models_list_size():
    models = get_model_list()

    assert len(expected_models) == len(models)

def test_model_type():
    models = get_model_list()

    assert all(isinstance(model, ModelCard) for model in models)

def test_model_ids():
    models = get_model_list()

    assert set(expected_models) == {model.id for model in models}

from dataclasses import dataclass


@dataclass
class ModelCard:
    """Stores basic information about a model."""
    id: str # Hugging Face model id
    name: str
    size: float  # Model size in billions of parameters

qwen3_06b = ModelCard(
    id="Qwen/Qwen3-0.6B",
    name="Qwen3 0.6B",
    size=0.6
)

minicpm5_1b = ModelCard(
    id="openbmb/MiniCPM5-1B",
    name="MiniCPM5 1B",
    size=1.0
)

tinyllama_1_1b = ModelCard(
    id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    name="TinyLlama 1.1B",
    size=1.1
)

qwen3_1_7b = ModelCard(
    id="Qwen/Qwen3-1.7B",
    name="Qwen3 1.7B",
    size=1.7
)

gemma4_e2b = ModelCard(
    id="google/gemma-4-E2B-it",
    name="Gemma 4 E2B",
    size=2.3
)

granite_4_2_3b = ModelCard(
    id="ibm-granite/granite-4.2-3b",
    name="Granite 4.2 3B",
    size=3.0
)

smollm3_3b = ModelCard(
    id="HuggingFaceTB/SmolLM3-3B",
    name="SmolLM3 3B",
    size=3.0
)

ministral_3_3b = ModelCard(
    id="mistralai/Ministral-3-3B-Instruct-2512",
    name="Ministral 3 3B",
    size=3.0
)

phi4_mini = ModelCard(
    id="microsoft/Phi-4-mini-instruct",
    name="Phi-4 Mini",
    size=3.8
)

qwen3_4b = ModelCard(
    id="Qwen/Qwen3-4B-Instruct-2507",
    name="Qwen3 4B",
    size=4.0
)

qwen3_5_4b = ModelCard(
    id="Qwen/Qwen3.5-4B",
    name="Qwen3.5 4B",
    size=4.0
)

olm_oe_1b_7b = ModelCard(
    id="allenai/OLMoE-1B-7B-0125-Instruct",
    name="OLMoE 1B-7B",
    size=7.0
)

fusechat_7b = ModelCard(
    id="FuseAI/FuseChat-7B-VaRM",
    name="FuseChat 7B",
    size=7.0
)

qwen2_5_7b = ModelCard(
    id="Qwen/Qwen2.5-7B-Instruct",
    name="Qwen2.5 7B",
    size=7.0
)

olmo3_7b = ModelCard(
    id="allenai/Olmo-3-7B-Instruct",
    name="OLMo 3 7B",
    size=7.0
)

def get_model_list() -> list[ModelCard]:
    return [qwen3_06b, minicpm5_1b, tinyllama_1_1b, qwen3_1_7b, gemma4_e2b, granite_4_2_3b, smollm3_3b, ministral_3_3b, phi4_mini, qwen3_4b, qwen3_5_4b, olm_oe_1b_7b, fusechat_7b, qwen2_5_7b, olmo3_7b]

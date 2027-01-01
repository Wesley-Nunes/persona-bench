from persona_bench.engine.models.base_model import BaseModel
from persona_bench.engine.models.causal_model import CausalModel
from persona_bench.engine.models.mistral_3_model import Mistral3Model
from persona_bench.engine.models.model_card import ModelCard
from persona_bench.engine.models.multimodal_model import MultimodalModel


class ModelFactory:

    @staticmethod
    def create(model_card: ModelCard) -> BaseModel:
        models = {
            "causal": CausalModel,
            "multimodal": MultimodalModel,
            "mistral3": Mistral3Model,
        }
        model_class = models.get(model_card.type)

        if model_class is None:
            raise ValueError(f"Unsupported model type: {model_card.type}")

        instance = model_class()
        instance.load(model_card.id)

        return instance


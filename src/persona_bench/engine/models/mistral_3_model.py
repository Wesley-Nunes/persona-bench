from transformers import Mistral3ForConditionalGeneration, MistralCommonBackend

from persona_bench.engine.models.base_model import BaseModel


class Mistral3Model(BaseModel):

    def load(self, model_id: str):
        self.backend = MistralCommonBackend.from_pretrained(model_id)
        self.model = Mistral3ForConditionalGeneration.from_pretrained(model_id, **self.kwargs)

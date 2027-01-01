from transformers import AutoModelForMultimodalLM, AutoProcessor

from persona_bench.engine.models.base_model import BaseModel


class MultimodalModel(BaseModel):

    def load(self, model_id: str):
        self.processor = AutoProcessor.from_pretrained(model_id)
        self.model = AutoModelForMultimodalLM.from_pretrained(model_id, **self.kwargs)

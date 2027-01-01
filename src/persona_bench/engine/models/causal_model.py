from transformers import AutoModelForCausalLM, AutoTokenizer

from persona_bench.engine.models.base_model import BaseModel


class CausalModel(BaseModel):

    def load(self, model_id: str):
        self.tokenizer = AutoTokenizer.from_pretrained(model_id)
        self.model = AutoModelForCausalLM.from_pretrained(model_id, **self.kwargs)



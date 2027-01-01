from abc import ABC, abstractmethod

import torch
from transformers import BitsAndBytesConfig


class BaseModel(ABC):

    def __init__(self, **kwargs) -> None:
        self.kwargs =  {
            "quantization_config": BitsAndBytesConfig(load_in_8bit=True),
            "device_map": "auto",
            "dtype": torch.float16,
        }

    @abstractmethod
    def load(self, model_id: str):
        pass

    @abstractmethod
    def generate(self, user_question: str):
        pass


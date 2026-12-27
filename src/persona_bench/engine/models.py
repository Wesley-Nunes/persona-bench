from dataclasses import dataclass


@dataclass
class ModelCard:
    """Stores basic information about a model."""
    id: str # Hugging Face model id
    name: str
    size: float  # Model size in billions of parameters


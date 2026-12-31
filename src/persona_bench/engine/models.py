from dataclasses import dataclass


@dataclass(frozen=True)
class ModelCard:
    """Stores basic information about a model."""
    id: str # Hugging Face model id
    name: str
    size: float  # Model size in billions of parameters

@dataclass(frozen=True)
class NumberedModelCard(ModelCard):
    """A ModelCard plus its 1-based position in the list."""
    number: int

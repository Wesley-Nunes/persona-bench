from dataclasses import dataclass
from datetime import datetime


@dataclass
class Session:
    id: int
    model_id: str
    created_at: datetime

@dataclass
class SessionCard:
    model_id: str

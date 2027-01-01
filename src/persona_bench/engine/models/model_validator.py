from typing import Annotated

from pydantic import AfterValidator, StringConstraints, TypeAdapter, ValidationInfo

_PART = r"[A-Za-z0-9_](?:[A-Za-z0-9_.-]*[A-Za-z0-9_])?"
_PATTERN = rf"^(?:{_PART}/)?{_PART}$"  # optional "org/" + name


def _check_id_naming_rules(value: str) -> str:
    if "--" in value or ".." in value:
        raise ValueError("model id cannot contain '--' or '..'")
    if value.endswith(".git"):
        raise ValueError("model id cannot end with '.git'")
    return value

def _check_id_is_known(value: str, info: ValidationInfo) -> str:
    if value not in info.context["known_ids"]:
        raise ValueError(f"unknown id: {value}")
    return value

ModelId = Annotated[
    str,
    StringConstraints(max_length=96, pattern=_PATTERN),
    AfterValidator(_check_id_naming_rules),
    AfterValidator(_check_id_is_known),
]

model_id_adapter = TypeAdapter(ModelId)

import pytest
from pydantic import ValidationError

from persona_bench.engine.models.model_validator import model_id_adapter

CONTEXT = {"known_ids": {"gpt2", "org/model"}}

@pytest.mark.parametrize("model_id", ["gpt2", "org/model"])
def test_accepts_known_ids(model_id):
    assert model_id_adapter.validate_python(model_id, context=CONTEXT) == model_id

@pytest.mark.parametrize("model_id", ["", "a/b/c", "-bad", "a..b", "org/other"])
def test_rejects_bad_ids(model_id):
    with pytest.raises(ValidationError):
        model_id_adapter.validate_python(model_id, context=CONTEXT)

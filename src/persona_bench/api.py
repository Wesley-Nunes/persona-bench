from persona_bench.engine.models import ModelCard, get_model_list


def query_models() -> list[ModelCard]:
    return sorted(get_model_list(), key=lambda m: m.size)

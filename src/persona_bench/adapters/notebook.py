from functools import cache

from IPython.display import Markdown, display

from persona_bench.api import get_models, set_model, setup


@cache
def _initialize() -> None:
    print("Initializing...")
    setup()

def is_notebook() -> bool:
    try:
        from IPython import get_ipython
        shell = get_ipython()
        return shell is not None and "IPKernelApp" in shell.config
    except (ImportError, AttributeError):
        return False

def require_notebook() -> None:
    if not is_notebook():
        raise RuntimeError("This code must be executed inside a Jupyter Notebook.")

def stringify_model_list() -> str:
    models = get_models()

    rows = [
        "| Number | Name | Size | Model ID |",
        "|---:|---|---:|---|",
    ]

    for model in models:
        rows.append(f"| {model.number} | {model.name} | {model.size:.1f}B | `{model.id}` |")

    complete_list = "\n".join(rows)

    return complete_list


def show_model_list() -> None:
    require_notebook()

    display(Markdown(stringify_model_list()))

def select_model(model_number: int) -> None:
    models = get_models()
    if not 1 <= model_number <= len(models):
        raise ValueError(
            f"model number must be between 1 and {len(models)}, got {model_number}! "
            "Consult `show_model_list` for available models."
        )

    model = models[model_number - 1]

    set_model(model.id)

    display(f"✔ Model Selected:{model.name}")


_initialize()


from functools import cache

from IPython.display import Markdown, display

from persona_bench.api import query_models, setup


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
    models = query_models()

    rows = [
        "| Number | Name | Size | Model ID |",
        "|---:|---|---:|---|",
    ]

    for i, model in enumerate(models):
        rows.append(f"| {i + 1} | {model.name} | {model.size:.1f}B | `{model.id}` |")
    complete_list = "\n".join(rows)

    return complete_list


def show_model_list() -> None:
    require_notebook()

    display(Markdown(stringify_model_list()))

_initialize()


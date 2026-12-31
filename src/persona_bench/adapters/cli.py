from functools import cache

import typer
from rich import box
from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import IntPrompt, Prompt
from rich.table import Table

from persona_bench.api import get_models, set_model, setup

app = typer.Typer(help="Persona Bench: Benchmark for personality adherence.")
console = Console()

@cache
def _initialize() -> None:
    print("Initializing...")
    print()
    setup()

@app.command("list")
def show_model_list():
    models = get_models()

    table = Table(
            title="Available models",
            caption=f"{len(models)} models",
            box=box.ROUNDED,
            header_style="violet",
    )
    table.add_column("Number")
    table.add_column("Name", style="bold")
    table.add_column("Size", justify="right", style="sky_blue1")
    table.add_column("Model ID", style="dodger_blue1", overflow="fold")

    for i, model in enumerate(models):
        table.add_row(f"{i + 1}", model.name, f"{model.size:.1f}B", model.id)

    console.print(table)

@app.command()
def select_model(model_number: int) -> None:
    models = get_models()
    if not 1 <= model_number <= len(models):
        raise ValueError(
            f"model number must be between 1 and {len(models)}, got {model_number}! "
            "Consult `list` for available models."
        )

    model = models[model_number - 1]

    set_model(model.id)

    console.print(f"[green]✔ Model Selected:[/] {escape(model.name)}")



def menu():
    console.print(Panel.fit("[bold deep_pink2]Persona Bench[/]\nBenchmark for personality adherence", border_style="violet"))

    while True:
        choice = Prompt.ask(
            "\nOptions",
            choices=["list", "select", "quit"],
            default="list"
        )

        try:
            match choice:
                case "list":
                    show_model_list()
                case "select":
                    select_model(IntPrompt.ask("Select a model by number"))
                case "quit":
                    break
        except typer.Exit:
            pass

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    _initialize()

    if ctx.invoked_subcommand is None:
        menu()

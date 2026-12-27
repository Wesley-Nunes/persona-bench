from functools import cache

import typer
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from persona_bench.api import query_models, setup

app = typer.Typer(help="Persona Bench: Benchmark for personality adherence.")
console = Console()

@cache
def _initialize() -> None:
    print("Initializing...")
    setup()

@app.command("list")
def show_model_list():
    models = query_models()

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


def menu():
    console.print(Panel.fit("[bold deep_pink2]Persona Bench[/]\nBenchmark for personality adherence", border_style="violet"))

    while True:
        choice = Prompt.ask("\nOptions",
                            choices=["list", "quit"],
                            default="list")

        try:
            match choice:
                case "list":
                    show_model_list()
                case "quit":
                    break
        except typer.Exit:
            pass

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    _initialize()

    if ctx.invoked_subcommand is None:
        menu()

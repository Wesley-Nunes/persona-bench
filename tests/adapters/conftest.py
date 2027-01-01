import pytest
from typer.testing import CliRunner

from persona_bench.adapters import cli


@pytest.fixture
def run():
    runner = CliRunner()

    def invoke(*args, input=None):
        return runner.invoke(cli.app, list(args), input=input)

    return invoke



import pytest


@pytest.fixture()
def db_env(tmp_path_factory):
    db_file = tmp_path_factory.mktemp("data") / "test.db"
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("PERSONA_BENCH_DB", str(db_file))
        yield db_file


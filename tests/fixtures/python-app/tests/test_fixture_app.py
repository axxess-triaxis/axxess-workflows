import os
from pathlib import Path

from fixture_app import add


def test_add():
    assert add(2, 3) == 5


def test_temp_dir_is_empty_and_outside_the_checkout():
    # CI sets FIXTURE_DATA_DIR through python-ci.yml's temp-dirs input.
    data_dir = Path(os.environ["FIXTURE_DATA_DIR"])
    assert data_dir.is_dir()
    assert not any(data_dir.iterdir())
    assert Path.cwd() not in data_dir.parents

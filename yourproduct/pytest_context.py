from pathlib import Path

import pytest

from yamldataclassconfig import build_path

from yourproduct import CONFIG


PATH_CONFIG_FOR_TEST = build_path(Path(__file__).parent.parent / "tests" / "config.yml.dist")


@pytest.fixture
def yaml_config(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(CONFIG, "FILE_PATH", PATH_CONFIG_FOR_TEST)
    CONFIG.load()


def test_something(yaml_config: None) -> None:
    """test something"""

"""Smoke tests: the package is installed, typed, and every module imports."""

from __future__ import annotations

import importlib
import importlib.metadata
import importlib.resources
import tomllib
from pathlib import Path

import pytest

import law_of_traits

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = Path(law_of_traits.__file__).resolve().parent


def _module_names() -> list[str]:
    """Dotted names of all modules in the package, found on disk, not by importing.

    Discovery by files means a module with a broken import fails its own test
    instead of silently disappearing from the list.
    """
    names = []
    for path in sorted(PACKAGE_DIR.rglob("*.py")):
        parts = list(path.relative_to(PACKAGE_DIR).with_suffix("").parts)
        if parts[-1] == "__main__":
            continue
        if parts[-1] == "__init__":
            parts.pop()
        if parts:
            names.append(".".join(["law_of_traits", *parts]))
    return names


def test_package_imports() -> None:
    assert law_of_traits.__name__ == "law_of_traits"


def test_package_is_typed() -> None:
    assert (importlib.resources.files("law_of_traits") / "py.typed").is_file()


def test_installed_version_matches_pyproject() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert importlib.metadata.version("law-of-traits") == pyproject["project"]["version"]


@pytest.mark.parametrize("module", _module_names())
def test_module_imports(module: str) -> None:
    importlib.import_module(module)

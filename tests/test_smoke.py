"""Every module imports and the compiled extension works."""

import importlib
from importlib.metadata import version

import pytest

from contagion import _core

MODULES = [
    "calibration",
    "clearing",
    "montecarlo",
    "network",
    "plotting",
    "risk_measures",
    "shocks",
    "variance_reduction",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name: str) -> None:
    assert importlib.import_module(f"contagion.{name}").__doc__


def test_extension_reports_the_package_version() -> None:
    assert _core.version() == version("interbank-contagion-mc")

"""Every module imports."""

import importlib

import pytest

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

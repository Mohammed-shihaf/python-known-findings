import importlib

import pytest

NUMBERS = range(1, 16)


def call(module, name, *args):
    """Call a function of the package by name."""
    return getattr(importlib.import_module("known_findings." + module), name)(*args)


@pytest.mark.parametrize("i", NUMBERS)
def test_values(i):
    assert call("empty_values", f"pick_{i:02d}", 1, True) == i + 1
    assert call("several_sources", f"rate_{i:02d}", 100, True) == 100 + i
    assert call("value_decisions", f"decide_{i:02d}", 5) == i
    assert call("value_routes", f"carry_{i:02d}", 1, None) == i + 1
    assert call("shared_values", f"shared_{i:02d}", False) == 0
    assert call("running_totals", f"add_up_{i:02d}", 1) == i + 1

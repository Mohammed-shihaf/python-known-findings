import importlib

import pytest

NUMBERS = range(1, 16)


def call(module, name, *args):
    """Call a function of the package by name."""
    return getattr(importlib.import_module("known_findings." + module), name)(*args)


@pytest.mark.parametrize("i", NUMBERS)
def test_limits(i):
    assert call("boundary_checks", f"one_side_{i:02d}", 1000) == "high"
    assert call("boundary_checks", f"both_sides_{i:02d}", i * 10) == "low"
    assert call("boundary_checks", f"both_sides_{i:02d}", i * 10 + 1) == "high"


@pytest.mark.parametrize("i", NUMBERS)
def test_paths(i):
    assert call("unreachable", f"early_exit_{i:02d}", 1) == i + 1
    assert call("independent_paths", f"two_steps_{i:02d}", True, True) == i + 3
    assert call("independent_paths", f"two_steps_{i:02d}", False, False) == i
    assert call("deep_paths", f"deep_{i:02d}", True, True, True) == i
    assert call("deep_paths", f"deep_{i:02d}", True, False, False) == 0
    assert call("deep_paths", f"deep_{i:02d}", False, False, False) == 0
    assert call("loop_passes", f"visit_{i:02d}", [1, 2, 3]) == i + 3


@pytest.mark.parametrize("i", NUMBERS)
def test_handlers_and_calls(i):
    assert call("error_handlers", f"parse_untested_{i:02d}", "7") == 7
    assert call("error_handlers", f"parse_tested_{i:02d}", "7") == 7
    assert call("error_handlers", f"parse_tested_{i:02d}", "x") == i
    assert call("call_targets", f"target_{i:02d}") == i
    assert call("call_routes", f"route_{i:02d}", False) == 0


@pytest.mark.parametrize("i", NUMBERS)
def test_conditions(i):
    assert call("combined_conditions", f"both_set_{i:02d}", True, True) == i
    assert call("combined_conditions", f"both_set_{i:02d}", False, True) == 0

import importlib

import pytest

NUMBERS = range(1, 16)


def call(module, name, *args):
    """Call a function of the package by name."""
    return getattr(importlib.import_module("known_findings." + module), name)(*args)


@pytest.mark.parametrize("i", range(1, 31))
def test_names_and_lines(i):
    assert call("naming_rules", f"loadOrder{i:02d}", 1) == i + 1
    assert call("long_lines", f"describe_{i:02d}").startswith(f"description {i:02d}")


@pytest.mark.parametrize("i", NUMBERS)
def test_arguments_and_names(i):
    assert call("many_arguments", f"total_{i:02d}", *range(10)) == 45 + i
    assert call("suppressed_warnings", f"keep_{i:02d}", 1) == i + 1
    with pytest.raises(NameError):
        call("broken_names", f"read_setting_{i:02d}")

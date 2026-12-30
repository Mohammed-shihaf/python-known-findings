import importlib

import pytest

NUMBERS = range(1, 16)


def call(module, name, *args):
    """Call a function of the package by name."""
    return getattr(importlib.import_module("known_findings." + module), name)(*args)


LISTS = ([], [1], [1, 2])


class Recorder:
    """Stands in for a database and for a thread."""

    def __init__(self):
        self.started = 0

    def query(self, text, key):
        """Return the query and its key."""
        return text, key

    def start(self):
        """Count a start."""
        self.started += 1


@pytest.mark.parametrize("i", NUMBERS)
def test_loops(i):
    for first in LISTS:
        for second in LISTS:
            assert len(call("growing_lists", f"pairs_{i:02d}", first, second)) == 1 + len(first) * len(second)
            for third in LISTS:
                expected = first[-1] + second[-1] + third[-1] + i if first and second and third else i
                assert call("nested_loops", f"compare_{i:02d}", first, second, third) == expected
        row = call("repeated_queries", f"load_{i:02d}", Recorder(), first)
        assert row == ((f"row {i}", first[-1]) if first else None)
        workers = [Recorder() for _ in first]
        assert call("thread_starts", f"launch_{i:02d}", workers) == i
        assert all(worker.started == 1 for worker in workers)


@pytest.mark.parametrize("i", NUMBERS)
def test_hot_code_and_cycles(i):
    assert call("performance.hot_code", f"price_{i:02d}", 100, False) == 100
    assert call(f"zz_cycles.pair_{i:02d}_a", "partner_a") == f"{i:02d}b"
    assert call(f"zz_cycles.pair_{i:02d}_b", "partner_b") == f"{i:02d}a"


def test_unused_imports_load():
    assert importlib.import_module("known_findings.unused_imports")

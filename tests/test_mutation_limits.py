import pytest

from known_findings.mutation import limits


@pytest.mark.parametrize("i", range(1, 16))
def test_weak_limits(i):
    check = getattr(limits, f"weak_limit_{i:02d}")
    assert check(0) is False
    assert check(1000) is True


@pytest.mark.parametrize("i", range(1, 16))
def test_strong_limits(i):
    check = getattr(limits, f"strong_limit_{i:02d}")
    assert check(0) is False
    assert check(i * 10 - 1) is False
    assert check(i * 10) is False
    assert check(i * 10 + 1) is True
    assert check(1000) is True

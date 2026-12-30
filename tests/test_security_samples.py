import importlib

import pytest

NUMBERS = range(1, 16)


def call(module, name, *args):
    """Call a function of the package by name."""
    return getattr(importlib.import_module("known_findings." + module), name)(*args)


@pytest.mark.parametrize("i", NUMBERS)
def test_inputs(i, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "sample.txt").write_text("x", encoding="utf-8")
    for kind, variable in (("unchecked", "REPORT"), ("checked", "EXPORT")):
        monkeypatch.setenv(f"KF_{variable}_{i:02d}", "sample.txt")
        with call("entry_points", f"open_{kind}_{i:02d}") as handle:
            assert handle.name == "sample.txt"


@pytest.mark.parametrize("i", NUMBERS)
def test_secrets(i, monkeypatch, capsys):
    monkeypatch.setenv(f"KF_LEAKED_TOKEN_{i:02d}", "not-a-real-token")
    monkeypatch.setenv(f"KF_KEPT_TOKEN_{i:02d}", "not-a-real-token")
    call("secret_outputs", f"show_token_{i:02d}")
    assert capsys.readouterr().out == "not-a-real-token\n"
    assert call("secret_outputs", f"has_token_{i:02d}") is True


@pytest.mark.parametrize("i", NUMBERS)
def test_deletions(i, tmp_path):
    for name, args in (("unchecked", ()), ("checked", ("admin",))):
        path = tmp_path / name
        path.write_text("x", encoding="utf-8")
        call("access_checks", f"delete_{name}_{i:02d}", *args, path)
        assert not path.exists()


def test_authorize_refuses():
    with pytest.raises(PermissionError):
        call("access_checks", "authorize", "guest")


class Stub:
    """Accepts any call and returns its own name."""

    def __getattr__(self, name):
        return lambda *args, **kwargs: name


def test_forbidden_practices(monkeypatch):
    module = importlib.import_module("known_findings.security_samples")
    for name in ("ElementTree", "os", "pickle", "random", "tempfile"):
        monkeypatch.setattr(module, name, Stub())
    stub = Stub()
    assert module.evaluate("1 + 1") == 2
    assert module.read_markup("x") == "fromstring"
    assert module.run_system("x") == "system"
    assert module.load_object(b"x") == "loads"
    assert module.load_yaml(stub, "x") == "load"
    assert module.fetch(stub, "x") == "get"
    assert len(module.hash_md5(b"x")) == 32
    assert len(module.hash_sha1(b"x")) == 40
    assert module.template_engine(stub) == "Environment"
    assert module.find_user(stub, "x") == "execute"
    assert module.start_server(stub) == "run"
    assert module.temporary_name() == "mktemp"
    assert module.pick_code() == "randint"
    assert module.open_permissions("x") == "chmod"
    assert module.listen_address().startswith("0.0")

"""Tests for the `idp` command line."""

from pathlib import Path

from idp.cli import main

CATALOG = str(Path(__file__).resolve().parents[1] / "catalog")


def test_services_list_shows_every_service(capsys):
    assert main(["--catalog", CATALOG, "services", "list"]) == 0
    out = capsys.readouterr().out
    for name in ("hello-api", "greeter-web", "nightly-report"):
        assert name in out


def test_service_show_includes_who_uses_it(capsys):
    assert main(["--catalog", CATALOG, "service", "show", "hello-api"]) == 0
    out = capsys.readouterr().out
    assert "Owner:" in out and "randy" in out
    assert "Used by:" in out and "greeter-web" in out


def test_service_show_unknown_name_fails(capsys):
    assert main(["--catalog", CATALOG, "service", "show", "nope"]) == 1
    assert "No service named 'nope'" in capsys.readouterr().err


def test_catalog_validate_passes_on_real_catalog(capsys):
    assert main(["--catalog", CATALOG, "catalog", "validate"]) == 0
    assert "Catalog OK" in capsys.readouterr().out


def test_catalog_validate_fails_on_bad_catalog(tmp_path, capsys):
    (tmp_path / "api.yaml").write_text("apiVersion: idp/v1\nkind: Service\nmetadata:\n  name: api\n")
    assert main(["--catalog", str(tmp_path), "catalog", "validate"]) == 1
    assert "owner is missing" in capsys.readouterr().out

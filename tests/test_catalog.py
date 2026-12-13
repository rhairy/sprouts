"""Tests for loading and validating the catalog."""

from pathlib import Path

import pytest

from idp.catalog import find_catalog_dir, load_catalog, validate

REPO_CATALOG = Path(__file__).resolve().parents[1] / "catalog"


def write(folder: Path, filename: str, body: str) -> None:
    (folder / filename).write_text(body)


def service_yaml(name: str, **spec: str) -> str:
    spec_lines = "".join(f"  {key}: {value}\n" for key, value in spec.items())
    return (
        "apiVersion: idp/v1\nkind: Service\n"
        f"metadata:\n  name: {name}\n  owner: someone\n"
        f"spec:\n{spec_lines or '  lifecycle: experimental\n'}"
    )


def problems_for(folder: Path) -> list[str]:
    return [p.message for p in validate(load_catalog(folder))]


def test_the_real_catalog_is_valid():
    assert validate(load_catalog(REPO_CATALOG)) == []


def test_a_valid_service_loads_with_its_fields(tmp_path):
    write(tmp_path, "api.yaml", service_yaml("api", environments="[dev, prod]", dependsOn="[]"))
    catalog = load_catalog(tmp_path)
    assert [s.name for s in catalog.services] == ["api"]
    assert catalog.get("api").environments == ["dev", "prod"]
    assert problems_for(tmp_path) == []


def test_missing_owner_is_a_problem(tmp_path):
    write(tmp_path, "api.yaml", "apiVersion: idp/v1\nkind: Service\nmetadata:\n  name: api\n")
    assert any("owner is missing" in m for m in problems_for(tmp_path))


@pytest.mark.parametrize("bad_name", ["Api", "my_api", "-api", "api-"])
def test_badly_formed_names_are_problems(tmp_path, bad_name):
    write(tmp_path, f"{bad_name}.yaml", service_yaml(bad_name))
    assert any("lowercase words joined by dashes" in m for m in problems_for(tmp_path))


def test_file_name_must_match_service_name(tmp_path):
    write(tmp_path, "other.yaml", service_yaml("api"))
    assert any("should be named api.yaml" in m for m in problems_for(tmp_path))


def test_unknown_lifecycle_and_environment_are_problems(tmp_path):
    write(tmp_path, "api.yaml", service_yaml("api", lifecycle="beta", environments="[staging]"))
    messages = problems_for(tmp_path)
    assert any("lifecycle 'beta'" in m for m in messages)
    assert any("environment 'staging'" in m for m in messages)


def test_dependency_on_unknown_service_is_a_problem(tmp_path):
    write(tmp_path, "api.yaml", service_yaml("api", dependsOn="[database]"))
    assert any("'database', which isn't in the catalog" in m for m in problems_for(tmp_path))


def test_broken_yaml_is_reported_not_raised(tmp_path):
    write(tmp_path, "api.yaml", "metadata: [unclosed")
    assert any("not valid YAML" in m for m in problems_for(tmp_path))


def test_other_kinds_are_ignored(tmp_path):
    write(tmp_path, "thing.yaml", "apiVersion: idp/v1\nkind: Resource\nmetadata:\n  name: thing\n")
    assert load_catalog(tmp_path).services == []


def test_find_catalog_dir_walks_up(tmp_path):
    (tmp_path / "catalog").mkdir()
    nested = tmp_path / "a" / "b"
    nested.mkdir(parents=True)
    assert find_catalog_dir(nested) == tmp_path / "catalog"

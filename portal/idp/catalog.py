"""The service catalog: reading `catalog/*.yaml` files and checking they're valid.

Every other part of Sprouts asks the catalog "what services exist?", so this
module is deliberately small and boring:

1. `load_catalog()` reads every YAML file in the catalog folder into `Service`
   objects. It never raises on bad data; problems are collected instead.
2. `validate()` runs each rule in `RULES` over the whole catalog and returns a
   list of `Problem`s. An empty list means the catalog is healthy.

To add a new field, add it to `Service` (and `_service_from_yaml`).
To add a new rule, write a function that takes a `Catalog` and yields
`Problem`s, then add it to `RULES`.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterator

import yaml

API_VERSION = "idp/v1"
LIFECYCLES = ("experimental", "production", "deprecated")
ENVIRONMENTS = ("dev", "prod")
NAME_PATTERN = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")  # e.g. "billing-api"


@dataclass
class Service:
    """One entry in the catalog: a piece of software and the facts about it."""

    name: str
    owner: str
    description: str = ""
    tags: list[str] = field(default_factory=list)
    lifecycle: str = "experimental"
    repo: str = ""
    template: str = ""
    environments: list[str] = field(default_factory=list)
    depends_on: list[str] = field(default_factory=list)
    links: dict[str, str] = field(default_factory=dict)
    source: Path | None = None  # the file this entry came from


@dataclass
class Problem:
    """Something wrong with a catalog file, phrased for a human."""

    source: Path | None
    message: str

    def __str__(self) -> str:
        where = self.source.name if self.source else "catalog"
        return f"{where}: {self.message}"


@dataclass
class Catalog:
    services: list[Service]
    load_problems: list[Problem]

    def get(self, name: str) -> Service | None:
        return next((s for s in self.services if s.name == name), None)

    def names(self) -> set[str]:
        return {s.name for s in self.services}


# --- Loading ---------------------------------------------------------------


def find_catalog_dir(start: Path | None = None) -> Path:
    """Find the `catalog/` folder by walking up from `start` (default: here)."""
    here = (start or Path.cwd()).resolve()
    for folder in (here, *here.parents):
        if (folder / "catalog").is_dir():
            return folder / "catalog"
    raise FileNotFoundError("No catalog/ folder found here or in any parent folder.")


def load_catalog(catalog_dir: Path) -> Catalog:
    services: list[Service] = []
    problems: list[Problem] = []
    for path in sorted(catalog_dir.glob("*.yaml")):
        try:
            data = yaml.safe_load(path.read_text())
        except yaml.YAMLError as err:
            problems.append(Problem(path, f"is not valid YAML ({err.__class__.__name__})"))
            continue
        if not isinstance(data, dict):
            problems.append(Problem(path, "should contain a YAML mapping (key: value pairs)"))
            continue
        if data.get("kind") != "Service":
            continue  # other kinds (e.g. a future "Resource") are skipped, not errors
        if data.get("apiVersion") != API_VERSION:
            problems.append(Problem(path, f"apiVersion should be {API_VERSION!r}"))
        services.append(_service_from_yaml(data, path))
    return Catalog(services, problems)


def _service_from_yaml(data: dict, path: Path) -> Service:
    metadata = data.get("metadata") or {}
    spec = data.get("spec") or {}
    return Service(
        name=str(metadata.get("name", "")),
        owner=str(metadata.get("owner", "")),
        description=str(metadata.get("description", "")),
        tags=list(metadata.get("tags") or []),
        lifecycle=str(spec.get("lifecycle", "experimental")),
        repo=str(spec.get("repo") or ""),
        template=str(spec.get("template") or ""),
        environments=list(spec.get("environments") or []),
        depends_on=list(spec.get("dependsOn") or []),
        links={k: str(v) for k, v in (spec.get("links") or {}).items() if v},
        source=path,
    )


# --- Validation rules -------------------------------------------------------

Rule = Callable[[Catalog], Iterator[Problem]]


def has_name_and_owner(catalog: Catalog) -> Iterator[Problem]:
    for s in catalog.services:
        if not s.name:
            yield Problem(s.source, "metadata.name is missing")
        if not s.owner:
            yield Problem(s.source, "metadata.owner is missing (every service needs an owner)")


def name_is_well_formed(catalog: Catalog) -> Iterator[Problem]:
    for s in catalog.services:
        if s.name and not NAME_PATTERN.match(s.name):
            yield Problem(s.source, f"name {s.name!r} should be lowercase words joined by dashes")
        if s.name and s.source and s.source.stem != s.name:
            yield Problem(s.source, f"file should be named {s.name}.yaml to match the service name")


def names_are_unique(catalog: Catalog) -> Iterator[Problem]:
    seen: dict[str, Service] = {}
    for s in catalog.services:
        if s.name in seen:
            yield Problem(s.source, f"service {s.name!r} is also defined in {seen[s.name].source}")
        seen[s.name] = s


def lifecycle_is_known(catalog: Catalog) -> Iterator[Problem]:
    for s in catalog.services:
        if s.lifecycle not in LIFECYCLES:
            yield Problem(s.source, f"lifecycle {s.lifecycle!r} should be one of {', '.join(LIFECYCLES)}")


def environments_are_known(catalog: Catalog) -> Iterator[Problem]:
    for s in catalog.services:
        for env in s.environments:
            if env not in ENVIRONMENTS:
                yield Problem(s.source, f"environment {env!r} should be one of {', '.join(ENVIRONMENTS)}")


def dependencies_exist(catalog: Catalog) -> Iterator[Problem]:
    known = catalog.names()
    for s in catalog.services:
        for dep in s.depends_on:
            if dep not in known:
                yield Problem(s.source, f"dependsOn {dep!r}, which isn't in the catalog")


RULES: list[Rule] = [
    has_name_and_owner,
    name_is_well_formed,
    names_are_unique,
    lifecycle_is_known,
    environments_are_known,
    dependencies_exist,
]


def validate(catalog: Catalog) -> list[Problem]:
    problems = list(catalog.load_problems)
    for rule in RULES:
        problems.extend(rule(catalog))
    return problems

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Sprouts is a home-grown internal developer platform (IDP), built mainly so its owner can learn what an IDP is by building each piece. Explanations matter as much as code: keep docs and READMEs in plain words, and when adding a piece, explain what it does and why in the folder's README.

The repo is at day zero: documentation, folder READMEs, one example catalog entry and one template skeleton. There is no code, build, lint or test tooling yet. When you add tooling, record its commands here.

## Architecture (planned)

The catalog is the hub: the other pieces read from or write to it.

- `catalog/`: one YAML file per service (`apiVersion: idp/v1`, `kind: Service`), loosely modeled on Backstage's `catalog-info.yaml`. Fields: `metadata.name/owner/tags`, `spec.lifecycle` (experimental | production | deprecated), `repo`, `template`, `environments`, `dependsOn`, `links`.
- `templates/<name>/`: "golden path" templates. Each has a `template.yaml` (`kind: Template`, with `spec.parameters`) and a `skeleton/` that is copied with `{{ name }}` / `{{ owner }}` substituted. A skeleton includes its own `catalog-info.yaml`, so every new service registers itself in the catalog.
- `portal/`: the planned `idp` CLI (`idp services list`, `idp new service <name>`, `idp service show <name>`) that renders templates and reads the catalog. A web UI or Backstage may come later.
- `platform/cicd|environments|secrets|observability/`: shared platform pieces that templated services use by default.

Flow: portal renders a template, which produces a new repo and a catalog entry; CI/CD builds and deploys it to an environment, pulling secrets, and the service emits logs and metrics to observability.

## Working on it

- Follow the phase order in `ROADMAP.md` (catalog, then templates, CI/CD, environments, secrets, observability, portal, guardrails) and tick its checkboxes as phases land.
- Language is Python (3.12+), runtime is Docker Compose; see `docs/decisions/0001-python-and-docker-compose.md`. Readability and ease of extension beat cleverness: small modules, type hints, few dependencies, no frameworks without a clear need. New platform pieces should be pluggable (a new template or catalog field should not need portal code changes where avoidable).
- Everything runs and deploys locally (no cloud, no hosted CI); see `docs/decisions/0002-everything-runs-locally.md`. Environments are separate Compose projects; `idp build` is the CI.
- Record significant choices as a new numbered file in `docs/decisions/`.
- `docs/what-is-an-idp.md` is the conceptual reference. Keep it and the README's area table in step with the layout.

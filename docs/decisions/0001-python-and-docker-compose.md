# 0001: Python for the platform, Docker Compose to run things

Date: 2026-12-13 · Status: accepted

## Decision
- Platform code (the `idp` CLI, catalog validation, template rendering) is written in **Python 3.12+**.
- Services and platform tools run locally with **Docker Compose** to start.

## Why
The main goal is that the code is easy to read and easy to extend.

- **Python** reads close to plain English, needs no compile step, and has the libraries this project needs built in or one install away: YAML (`pyyaml`), templating (`jinja2`), a CLI (`typer` or the standard library's `argparse`), and validation (`pydantic`). Most IDP tooling examples and cloud SDKs also have first-class Python support.
- **Docker Compose** is one YAML file that says "run these containers together". It shows the core ideas (containers, environments, networking, config, secrets) without Kubernetes' extra layers. Everything runs on one laptop with `docker compose up`.

## Trade-offs
- Go would give a single binary and is common in platform tools, but is wordier to read for a learning project.
- Kubernetes (`kind`) is what many real IDPs target. Once the basics work under Compose, a later phase can add a `kind` environment so the two can be compared. The environment definitions in `platform/environments/` should stay simple enough to make that move possible.

# Sprouts: Randy's Internal Developer Platform

A home-grown **internal developer platform**, built mostly to learn what one actually is by building the pieces.

## So what the hell is an IDP?

An internal developer platform is the set of tools, templates and automation a company puts in front of its developers so they can ship software **without filing tickets or knowing every detail of the infrastructure**.

Think of it like a well-run kitchen. The cooks (developers) shouldn't have to build the stove, wire the gas, or chase down ingredients every time they make a dish. The platform team sets up the kitchen, stocks it, and puts up a menu of "recipes" so a cook can say *"I want a new web service"* and get one, wired up correctly, in minutes.

The key idea is **self-service with guardrails**: developers can do things themselves, and the platform makes the right way the easy way.

Popular examples: [Backstage](https://backstage.io) (Spotify's open-source portal), Port, Humanitec, Cortex. Most companies glue several tools together. That's what we'll do here, in a small, understandable way.

**Sprouts runs entirely on your own machine** and deploys services to it with Docker Compose. No cloud account needed. You need Docker and Python 3.12+.

## The pieces an IDP covers

| Area | The question it answers | In this repo |
|---|---|---|
| **Service catalog** | "What software do we have, who owns it, and where does it run?" | [`catalog/`](catalog/) |
| **Scaffolding / templates** | "How do I start a new service the right way?" | [`templates/`](templates/) |
| **CI/CD** | "How does my code get tested and deployed automatically?" | [`platform/cicd/`](platform/cicd/) |
| **Environments & infrastructure** | "Where does it run (dev, staging, prod), and how do I get a database?" | [`platform/environments/`](platform/environments/) |
| **Secrets** | "Where do passwords and API keys live, safely?" | [`platform/secrets/`](platform/secrets/) |
| **Observability** | "Is it healthy? Why is it slow? What broke?" (logs, metrics, traces, alerts) | [`platform/observability/`](platform/observability/) |
| **Docs** | "How does this thing work?" kept next to the code | [`docs/`](docs/) |
| **Self-service portal** | One place (UI or CLI) to do all of the above | [`portal/`](portal/) |

A few cross-cutting concerns show up in all of them: **identity & access** (who can do what), **policy** (e.g. "every service must have an owner"), and **scorecards** (how well a service follows the standards).

See [docs/what-is-an-idp.md](docs/what-is-an-idp.md) for a longer, plain-words walk-through of each piece.

## How it fits together

```
 developer
    │  "create a service called billing-api"
    ▼
 ┌─────────────┐   reads/writes   ┌───────────────┐
 │   portal    │ ───────────────▶ │    catalog    │  (what exists, who owns it)
 │  (CLI / UI) │                  └───────────────┘
 └─────┬───────┘
       │ renders a template
       ▼
 ┌─────────────┐   push   ┌──────────┐  deploy  ┌──────────────┐
 │ new repo    │ ───────▶ │  CI/CD   │ ───────▶ │ environments │
 │ from        │          └──────────┘          │ dev/stg/prod │
 │ templates/  │               │ pulls secrets  └──────┬───────┘
 └─────────────┘               ▼                       │ emits logs/metrics
                         ┌──────────┐           ┌──────▼────────┐
                         │ secrets  │           │ observability │
                         └──────────┘           └───────────────┘
```

## Repo layout

```
catalog/                 service catalog entries (one YAML file per service)
templates/               "golden path" templates for new services
platform/cicd/           reusable CI/CD pipeline definitions
platform/environments/   environment definitions and infra-as-code
platform/secrets/        how secrets are stored and injected
platform/observability/  logging, metrics, tracing, alerting setup
portal/                  the self-service CLI/UI that ties it together
docs/                    explanations and decisions
```

## Roadmap

See [ROADMAP.md](ROADMAP.md). Short version: start with a catalog and one template, then a tiny CLI, then add CI/CD, environments, secrets and observability one at a time, learning each as we go.

## Status

Phase 1 (the service catalog) works. Try it:

```
python3 -m venv .venv && .venv/bin/pip install -e '.[dev]'
source .venv/bin/activate
idp services list
idp service show greeter-web
idp catalog validate
```

Setup details are in [portal/README.md](portal/README.md).

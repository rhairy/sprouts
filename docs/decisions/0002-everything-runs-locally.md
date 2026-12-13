# 0002: Everything runs locally

Date: 2026-12-13 · Status: accepted

## Decision
Sprouts runs entirely on your own machine, and it deploys services to your own machine. No cloud account, hosted CI or remote server is needed.

- **Deploy target:** Docker Compose on your machine (see 0001). Each environment (`dev`, `prod`) is its own Compose project, so they're separate side by side.
- **CI:** the `idp build` command runs lint, tests and the image build locally, instead of a hosted CI service.
- **Infrastructure:** shared resources like databases are containers that `idp` adds to an environment.
- **Secrets:** kept in a local store outside the repo and injected at deploy time.
- **Observability:** Prometheus, Loki and Grafana run in Compose too.

## Why
It's cheap, fast to try things, and every moving part is visible on one machine, which suits learning. The same ideas map onto hosted platforms later: an environment becomes a cluster or cloud account, `idp build` becomes a CI pipeline, and the secret store becomes Vault or a cloud secret manager.

## Requirements
Docker (with Compose v2) and Python 3.12+.

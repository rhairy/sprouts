# Roadmap

Built in small phases. Each phase should end with something that works end to end, however tiny, so every piece is understood before the next one is added.

## Phase 0: Understand (done)
- [x] Write down what an IDP is and what each piece does (`README.md`, `docs/what-is-an-idp.md`)
- [x] Pick a language: **Python** (see `docs/decisions/0001-python-and-docker-compose.md`)
- [x] Pick a runtime: **Docker Compose** on your own machine to start; Kubernetes (`kind`) is a later, optional step

## Phase 1: Catalog (done)
- [x] Define a catalog entry format (documented in `catalog/README.md`, enforced by `portal/idp/catalog.py`)
- [x] Add 2–3 example services
- [x] Validate entries automatically (`idp catalog validate`, run by the git pre-commit hook)
- [x] `idp services list` and `idp service show <name>`

## Phase 2: Scaffolding (the "golden path") (next)
- [ ] Finish `templates/service-basic` (a tiny web service with a Dockerfile, health check and README)
- [ ] `idp new service <name>`: render a template and register it in the catalog

## Phase 3: Build & test pipeline (local CI)
- [ ] `idp build <service>`: lint, run tests and build the container image on your machine
- [ ] Templates include what `idp build` needs, so every new service gets it for free
- [ ] Optional: run it automatically from a git pre-push hook

## Phase 4: Environments & local deploys
- [ ] Define local `dev` and `prod` environments, each its own Docker Compose project with its own network and ports
- [ ] `idp deploy <service> --env dev`: build if needed, then start or update the service in that environment
- [ ] `idp status` / `idp logs <service>`: see what's running where
- [ ] Self-service infrastructure: `idp provision postgres --for <service>` adds a database container and hands the service its connection details

## Phase 5: Secrets
- [ ] A local secret store outside git (start: per-environment files under `~/.sprouts/secrets/`; later: SOPS with a local `age` key)
- [ ] `idp secret set <service> <KEY>`; secrets are injected into containers at deploy time, never written into the repo

## Phase 6: Observability
- [ ] Standard structured logging in the template
- [ ] A local observability stack in Compose: Prometheus (metrics), Loki (logs), Grafana (dashboards) and a basic alert
- [ ] Link each catalog entry to its dashboards

## Phase 7: Portal
- [ ] `idp` CLI covers: list services, create service, show a service's status, links, owner
- [ ] Optional: a small local web UI, or try running Backstage on top of the catalog to compare

## Phase 8: Guardrails & scorecards
- [ ] Policies (e.g. "`prod` deploys need a passing `idp build`")
- [ ] Scorecards: rate each service on docs, tests, alerts, ownership

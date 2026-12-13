# Roadmap

Built in small phases. Each phase should end with something that works end to end, however tiny, so every piece is understood before the next one is added.

## Phase 0: Understand (done)
- [x] Write down what an IDP is and what each piece does (`README.md`, `docs/what-is-an-idp.md`)
- [x] Pick a language: **Python** (see `docs/decisions/0001-python-and-docker-compose.md`)
- [x] Pick a runtime: **Docker Compose** on your own machine to start; Kubernetes (`kind`) is a later, optional step

## Phase 1: Catalog (next)
- [ ] Define a catalog entry format (`catalog/schema.yaml`)
- [ ] Add 2–3 example services
- [ ] Validate entries in CI (every service has an owner, a lifecycle, a repo link)

## Phase 2: Scaffolding (the "golden path")
- [ ] Finish `templates/service-basic` (a tiny web service with a Dockerfile, health check and README)
- [ ] `idp new service <name>`: render a template and register it in the catalog

## Phase 3: CI/CD
- [ ] A reusable GitHub Actions workflow: lint, test, build image
- [ ] Templates use it by default, so every new service gets CI for free

## Phase 4: Environments
- [ ] Define `dev` and `prod` environments
- [ ] Deploy a templated service to `dev` automatically on merge
- [ ] Infrastructure-as-code for one shared resource (e.g. a Postgres database) via Terraform or OpenTofu

## Phase 5: Secrets
- [ ] Choose a store (start: GitHub Actions secrets or SOPS; later: Vault or a cloud secret manager)
- [ ] Inject secrets into deployed services without them ever living in git in plain text

## Phase 6: Observability
- [ ] Standard structured logging in the template
- [ ] Metrics + dashboards (Prometheus + Grafana) and a basic alert
- [ ] Link each catalog entry to its dashboards

## Phase 7: Portal
- [ ] `idp` CLI covers: list services, create service, show a service's status, links, owner
- [ ] Optional: a web UI, or try running Backstage on top of the catalog to compare

## Phase 8: Guardrails & scorecards
- [ ] Policies (e.g. "prod deploys need a passing CI run")
- [ ] Scorecards: rate each service on docs, tests, alerts, ownership

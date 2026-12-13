# What is an internal developer platform, in plain words

## The problem it solves

At a small company, a developer who wants to ship a new service just does everything: makes a repo, writes a Dockerfile, sets up CI, gets a server, puts passwords somewhere, and hopes someone notices when it breaks.

At a bigger company that falls apart. Every team does it differently, nobody knows what's running where, setting up a new service takes weeks of tickets, and security has no idea where the secrets are.

An IDP fixes this by turning "the way we do things" into **products the developers can use themselves**. The team that builds it is usually called a *platform team*, and the practice is called *platform engineering*.

## The pieces

### 1. Service catalog
A list of every piece of software the company runs: its name, owner, repo, docs, dashboards, what it depends on. Usually one small YAML file per service, stored next to the code. It's the IDP's "phone book" and almost every other feature reads from it.

### 2. Scaffolding and templates ("golden paths")
Pre-built starting points: "new Python web API", "new scheduled job". Using one gives you a repo that already has the right folder layout, Dockerfile, CI pipeline, logging and health checks. A golden path isn't mandatory, but it's so much easier than the alternative that people take it.

### 3. CI/CD
**Continuous integration**: every push is automatically built and tested. **Continuous delivery/deployment**: passing code is automatically shipped to an environment. The platform provides shared pipeline definitions so each team doesn't reinvent them.

### 4. Environments and infrastructure
Places code runs: `dev` for experimenting, `staging` for a final check, `prod` for real users. Plus the infrastructure services need: databases, queues, storage buckets. A good IDP lets a developer ask for these ("I need a Postgres database") and get them, built with infrastructure-as-code (Terraform, OpenTofu, Pulumi) so it's repeatable.

### 5. Secrets management
Passwords, API keys and certificates must never sit in git in plain text. The platform provides a safe store (Vault, AWS Secrets Manager, SOPS-encrypted files, etc.) and a standard way to hand secrets to a running service.

### 6. Observability
How you know what your software is doing:
- **Logs**: what happened ("user 42 logged in")
- **Metrics**: numbers over time (requests per second, error rate)
- **Traces**: the path of one request across many services
- **Alerts**: wake someone up when a number goes bad

The platform wires all of this up by default so every new service is observable from day one.

### 7. Docs
Documentation that lives in the repo next to the code ("docs as code") and is surfaced in the portal, so it's findable and stays current.

### 8. Self-service portal
The front door: a web UI (like Backstage) and/or a CLI where a developer can browse the catalog, create a service from a template, see their deploys and dashboards, and request infrastructure. It's mostly a friendly face on top of the other seven pieces.

## Cross-cutting ideas
- **Identity and access**: who is allowed to deploy to prod, read a secret, etc.
- **Policy as code**: rules checked automatically ("every service has an owner").
- **Scorecards**: a grade for each service on how well it follows the standards.
- **Platform as a product**: the platform team treats developers as customers. If nobody uses the golden path, the path is wrong, not the developers.

## What an IDP is *not*
- Not one tool you buy. It's a combination, usually with a portal on top.
- Not a replacement for DevOps knowledge. It packages that knowledge so not everyone needs all of it.
- Not a cage. Good platforms make the right way easy, while still letting teams step off the path when they have a real reason.

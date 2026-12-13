# Service catalog

The catalog is the platform's phone book: one YAML file per service saying what it is, who owns it, where it runs and what it depends on. Every other part of Sprouts reads from it.

See [`hello-api.yaml`](hello-api.yaml) for a commented example. The format is loosely modeled on Backstage's `catalog-info.yaml`.

| Field | Required | Meaning |
|---|---|---|
| `metadata.name` | yes | lowercase-with-dashes, and the file must be named `<name>.yaml` |
| `metadata.owner` | yes | who to ask about the service |
| `metadata.description`, `metadata.tags` | no | free text, and labels for grouping |
| `spec.lifecycle` | no | `experimental` (default), `production` or `deprecated` |
| `spec.template` | no | the golden-path template it was created from |
| `spec.environments` | no | where it's deployed: `dev`, `prod` |
| `spec.dependsOn` | no | other catalog services it calls (they must exist) |
| `spec.links` | no | named links, e.g. `docs`, `dashboard` |

## Commands

```
idp services list          # everything in the catalog
idp service show <name>    # one service, including who depends on it
idp catalog validate       # check every file; exits non-zero on problems
```

## How it works

The code is in [`portal/idp/catalog.py`](../portal/idp/catalog.py). Loading turns each file into a `Service`; validation runs a list of small rules over all of them (owner present, names well formed and unique, known lifecycle and environments, dependencies exist). To add a rule, write one short function and add it to `RULES`.

The git pre-commit hook in `.githooks/` runs `idp catalog validate`, so a broken catalog can't be committed. That's Sprouts' local version of "validate in CI".

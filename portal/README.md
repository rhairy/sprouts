# Portal

The front door to the platform: the `idp` command. The code lives in [`idp/`](idp/), with `cli.py` as the entry point.

## Set up (once)

From the repo root:

```
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'
source .venv/bin/activate          # puts `idp` on your PATH
git config core.hooksPath .githooks  # validate the catalog on every commit
```

## Commands so far

```
idp services list            # read the catalog
idp service show <name>      # owner, environments, dependencies, links
idp catalog validate         # check the catalog for problems
```

Coming in later phases: `idp new service`, `idp build`, `idp deploy`, `idp status`, `idp logs`, `idp provision`, `idp secret`.

## Adding a command

Write a `cmd_*` function in `cli.py` that takes the parsed arguments and returns an exit code, then register it in `build_parser()`. Keep platform logic in its own module (like `catalog.py`) and keep `cli.py` to parsing and printing.

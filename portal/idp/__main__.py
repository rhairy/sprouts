"""Lets you run the CLI as `python -m idp` as well as `idp`."""

from idp.cli import main

raise SystemExit(main())

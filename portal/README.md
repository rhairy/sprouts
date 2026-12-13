# Portal

The front door to the platform. Starting as a small `idp` CLI:

```
idp services list            # read the catalog
idp new service <name>       # render a template, register it in the catalog
idp service show <name>      # owner, repo, environments, links
```

A web UI (or Backstage on top of `catalog/`) may come later.

# CI/CD

The "build, test, ship" pipeline. In Sprouts it runs on your machine: `idp build <service>` lints, runs tests and builds the container image, and `idp deploy` ships the image to a local environment. Hosted CI (like GitHub Actions) does the same job on a server; that can be added later.

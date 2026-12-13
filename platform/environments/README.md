# Environments & infrastructure

Where services run. Sprouts has local `dev` and `prod` environments, each a separate Docker Compose project on your machine with its own network and ports. Shared infrastructure, like a Postgres database, is a container that `idp provision` adds to an environment.

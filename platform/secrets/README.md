# Secrets

How secrets are stored and delivered to services. Rule one: nothing secret is ever committed. Sprouts keeps secrets in a local store outside the repo (`~/.sprouts/secrets/`, later SOPS-encrypted) and injects them into containers at deploy time.

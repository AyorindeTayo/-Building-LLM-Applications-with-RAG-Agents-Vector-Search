# Next steps

## What we covered

- The UI, API and data are separate parts.
- Docker Compose starts everything in the right order.
- CI checks code, search quality and the whole stack on every push.

## Before you put it online

This project is made for learning on your own computer. For real users you still need:

- [ ] **Login.** The API is open. Anyone who can reach it can use your LLM key.
- [ ] **Limits.** Set a spending limit at your LLM provider, and limit requests per user.
- [ ] **HTTPS,** so nobody can read the traffic.
- [ ] **Backups** of PostgreSQL, tested at least once.
- [ ] **Privacy.** Tell users that their questions are stored, and delete old ones.
- [ ] **Alerts** for errors and cost.

The workflow [`deploy-aws.yml`](../../.github/workflows/deploy-aws.yml) can update an existing AWS ECS service.
See [step 11 of the main README](../../README.md#deploy-to-aws-optional).

## Now build your own

The best way to learn this is to do it again with data you care about. Continue with the
[capstone](../capstone/README.md).

---

[← CI/CD](03-ci-cd.md) · [Module overview](README.md) · [Capstone →](../capstone/README.md)

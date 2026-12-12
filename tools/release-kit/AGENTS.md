# Acme Shop: notes for coding agents

<!-- Last reviewed 2026-11-30 by the platform team. -->

Acme Shop is a Node 20 and Express service with an Angular front end, a SQLite database in development and
Postgres in production. [Architecture overview](https://example.com/acme-shop/architecture) lives in the wiki.

![build status](https://img.shields.io/badge/build-passing-brightgreen)

## Setup

1. `npm ci` installs dependencies from the lockfile.
2. Copy `.env.example` to `.env` and fill in the values from the team vault. Never commit `.env`.
3. `npm run serve` starts the API on http://localhost:3000.

## Rules

- Run `npm test` and `npm run lint` before you open a pull request.
- Do not commit secrets, tokens or customer data. If you find one in the history, tell the security team.
- Never print secret values in logs, pull request text or chat. Name the variable instead.
- Do not edit generated files under `dist/`; change the source and rebuild.
- Do not add a dependency without a licence check (`/sbom`) and a note in the pull request.
- Ask before running anything that changes shared infrastructure, the production database or billing.

## Style

TypeScript strict mode, two-space indent, no default exports. Keep functions short and name tests after the
behaviour they protect.

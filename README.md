# Spec to Agent Scaffold

A generator that turns structured product specs into typed Python agent service skeletons.

## Problem

Teams repeatedly rewrite the same boilerplate for tool registration, config, evals, and deployment.

## Users

Solo builders, agencies, AI product teams

## Core Capabilities

- Parse a structured spec file
- Generate service, config, and test skeletons
- Emit a default eval harness
- Create deployment-ready project docs

## Why This Matters

Agent projects still have a high setup tax despite repeated architectural patterns.

## Architecture

- `core`: domain logic for spec to agent scaffold.
- `cli`: operator-facing entrypoint for local workflows and smoke checks.
- `docs/`: product notes, roadmap, and architecture decisions.
- `tests/`: baseline regression coverage for the project contract.

## Local Usage

```bash
uv run spec-to-agent-scaffold summary
uv run spec-to-agent-scaffold capabilities
uv run spec-to-agent-scaffold roadmap
```

## Initial Stack Direction

Python, Jinja, Pydantic, FastAPI

## Delivery Standard

- Clear product thesis
- Setup that works locally
- Tests for the primary contract
- Documentation for roadmap and architecture
- Space for production integrations in the next iteration

## Showcase

This repository ships with a static Vercel-ready landing page for demos and previews.

```bash
vercel deploy -y
```

The deployed site presents Spec to Agent Scaffold as a standalone product page.

# Spec to Agent Scaffold

Python scaffold generator for teams that want to turn structured product specs into typed AI agent service skeletons instead of rebuilding the same boilerplate on every project.

## What It Does

`spec-to-agent-scaffold` is aimed at the recurring setup layer behind agent products: service wiring, typed models, configuration, basic tests, and evaluation hooks. The goal is to move from "idea in a spec doc" to "repository with a working project contract" much faster.

Core outcomes:

- Parse structured specs into a normalized project contract
- Generate typed Python package scaffolding
- Create starter docs, tests, and evaluation placeholders
- Give teams a consistent baseline for agent-service delivery

## Why It Exists

Agent projects still pay the same setup tax repeatedly: config loading, package layout, test harnesses, typed request models, deployment notes, and placeholder evaluation plumbing. This repository positions that repeated setup as a productized generator rather than a one-off script.

## What Ships Today

This repository currently ships an honest showcase-state implementation:

- A Python CLI scaffold in `src/spec_to_agent_scaffold/`
- Typed project metadata in `project.json`
- Architecture and roadmap notes in `docs/`
- Baseline regression coverage in `tests/`
- A Vercel-ready landing page (`index.html`, `styles.css`) used for demos and public previews

## Repository Layout

- `src/spec_to_agent_scaffold/`: CLI entrypoint, models, and catalog metadata
- `docs/`: roadmap and architecture notes
- `tests/`: baseline contract tests
- `index.html` and `styles.css`: static marketing page for the project

## Quickstart

```bash
git clone https://github.com/IgnazioDS/spec-to-agent-scaffold.git
cd spec-to-agent-scaffold
uv sync

uv run spec-to-agent-scaffold summary
uv run spec-to-agent-scaffold capabilities
uv run spec-to-agent-scaffold roadmap
```

## Planned Stack Direction

Python, Pydantic, Jinja, FastAPI, evaluation tooling

## Showcase Site

The repository includes a static landing page for lightweight demos and portfolio visibility.

```bash
vercel deploy -y
```

## License

MIT — see [LICENSE](./LICENSE).

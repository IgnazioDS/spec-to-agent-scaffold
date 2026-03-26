from __future__ import annotations

import unittest

from spec_to_agent_scaffold.cli import run


class CliTests(unittest.TestCase):
    def test_summary(self) -> None:
        output = run(["summary"])
        self.assertIn("Spec to Agent Scaffold", output)
        self.assertIn("Teams repeatedly rewrite the same boilerplate for tool registration, config, evals, and deployment.", output)

    def test_capabilities(self) -> None:
        output = run(["capabilities"])
        self.assertIn("Core capabilities:", output)
        self.assertIn("Parse a structured spec file", output)

    def test_roadmap(self) -> None:
        output = run(["roadmap"])
        self.assertIn("# Roadmap", output)
        self.assertIn("## Phase 1", output)


if __name__ == "__main__":
    unittest.main()

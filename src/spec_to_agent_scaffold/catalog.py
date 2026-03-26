from __future__ import annotations

import json
from importlib.resources import files

from .models import ProjectSpec


def load_project() -> ProjectSpec:
    data_path = files("spec_to_agent_scaffold").joinpath("project.json")
    return ProjectSpec(**json.loads(data_path.read_text(encoding="utf-8")))

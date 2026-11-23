"""JSON persistence layer.

The application is small, so a single JSON file is enough. Keeping all the
file access in one class makes the services easy to unit-test with a
temporary database.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

DEFAULT_DATABASE = Path("data/db.json")
EMPTY_DATABASE: Dict[str, list] = {"students": [], "courses": []}


class JsonRepository:
    """Read and write the application database stored as JSON."""

    def __init__(self, path: str | Path = DEFAULT_DATABASE) -> None:
        self.path = Path(path)

    def read(self) -> Dict[str, Any]:
        if not self.path.exists():
            return {key: list(value) for key, value in EMPTY_DATABASE.items()}
        with self.path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        for key, default in EMPTY_DATABASE.items():
            data.setdefault(key, list(default))
        return data

    def write(self, data: Dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=False)
            handle.write("\n")

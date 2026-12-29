"""Action SHA lockfile loading and validation."""
import json
from pathlib import Path
import re

LOCKED_SHA = re.compile(r"^[0-9a-f]{40}$", re.IGNORECASE)


def load_lockfile(path: Path) -> dict[str, str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read action lockfile {path}: {exc}") from exc
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("actions"), dict):
        raise ValueError("Action lockfile must contain version: 1 and an actions mapping.")
    actions = data["actions"]
    for name, sha in actions.items():
        if not isinstance(name, str) or not name or not isinstance(sha, str) or not LOCKED_SHA.fullmatch(sha):
            raise ValueError(f"Invalid locked action entry: {name!r}. Expected a full 40-character SHA.")
    return actions

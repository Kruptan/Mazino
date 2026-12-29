"""Action SHA lockfile loading and validation."""
import json
from pathlib import Path
import re

LOCKED_SHA = re.compile(r"^[0-9a-f]{40}$", re.IGNORECASE)


class _DuplicateLockfileKey(ValueError):
    """Raised when a JSON object repeats a key."""


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise _DuplicateLockfileKey(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_lockfile(path: Path) -> dict[str, str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_object)
    except _DuplicateLockfileKey as exc:
        raise ValueError(f"Cannot read action lockfile {path}: {exc}") from exc
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read action lockfile {path}: {exc}") from exc
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("actions"), dict):
        raise ValueError("Action lockfile must contain version: 1 and an actions mapping.")
    actions = data["actions"]
    for name, sha in actions.items():
        if not isinstance(name, str) or not name or not isinstance(sha, str) or not LOCKED_SHA.fullmatch(sha):
            raise ValueError(f"Invalid locked action entry: {name!r}. Expected a full 40-character SHA.")
    return actions

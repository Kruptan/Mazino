"""Stable finding fingerprints and baseline file handling."""
import hashlib
import json
from pathlib import Path
import re

from .rules import Finding

FINGERPRINT_PATTERN = re.compile(r"^[0-9a-f]{64}$", re.IGNORECASE)


def canonical_finding_path(file: str) -> str:
    """Normalize path separators and redundant leading current-directory markers."""
    normalized = file.replace("\\", "/")
    while normalized.startswith("./"):
        normalized = normalized[2:]
    return normalized


def fingerprint(finding: Finding) -> str:
    identity = "\0".join((finding.rule_id, canonical_finding_path(finding.file), finding.location))
    return hashlib.sha256(identity.encode("utf-8")).hexdigest()


def load_baseline(path: Path) -> set[str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read baseline {path}: {exc}") from exc
    if not isinstance(data, dict) or data.get("version") != 1:
        raise ValueError(f"Unsupported baseline format: {path}")
    fingerprints = data.get("fingerprints")
    if not isinstance(fingerprints, list) or not all(
        isinstance(item, str) and FINGERPRINT_PATTERN.fullmatch(item)
        for item in fingerprints
    ):
        raise ValueError(f"Invalid fingerprints in baseline: {path}")
    return set(fingerprints)


def write_baseline(path: Path, findings: list[Finding]) -> None:
    data = {"version": 1, "fingerprints": sorted({fingerprint(item) for item in findings})}
    try:
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    except OSError as exc:
        raise ValueError(f"Cannot write baseline {path}: {exc}") from exc


def filter_new_findings(findings: list[Finding], known: set[str]) -> list[Finding]:
    return [item for item in findings if fingerprint(item) not in known]

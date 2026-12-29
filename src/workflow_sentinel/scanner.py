"""Workflow discovery, parsing, and security analysis."""
from pathlib import Path
from typing import Any
import yaml
from .rules import Finding, analyze_workflow

def discover_workflows(target: Path) -> list[Path]:
    if target.is_file():
        return [target] if target.suffix.lower() in {".yml", ".yaml"} else []
    if not target.is_dir():
        raise FileNotFoundError(f"Path does not exist: {target}")
    ignored_directories = {".git", ".venv", "venv", "node_modules", "vendor", "__pycache__"}
    return sorted(
        p for p in target.rglob("*")
        if p.is_file()
        and p.suffix.lower() in {".yml", ".yaml"}
        and not ignored_directories.intersection(p.parts)
    )

def scan_file(path: Path) -> list[Finding]:
    try:
        document: Any = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ValueError(f"Cannot read workflow {path}: {exc}") from exc
    if not isinstance(document, dict):
        raise ValueError(f"Workflow must contain a YAML mapping: {path}")
    return analyze_workflow(document, str(path))

def scan(target: Path) -> list[Finding]:
    files = discover_workflows(target)
    if not files:
        raise ValueError(f"No .yml or .yaml workflow files found in {target}")
    findings: list[Finding] = []
    for path in files:
        findings.extend(scan_file(path))
    return findings

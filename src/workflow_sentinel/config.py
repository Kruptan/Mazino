"""Validated YAML configuration for rule overrides and path exclusions."""
from dataclasses import replace
from fnmatch import fnmatch
from pathlib import Path
from typing import Any
import yaml

from .rules import Finding

SEVERITIES = {"info", "warning", "high", "critical"}
RULE_IDS = {f"WS{i:03d}" for i in range(1, 10)}

def load_config(path: Path) -> dict[str, Any]:
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ValueError(f"Cannot read config {path}: {exc}") from exc
    if data is None:
        data = {}
    if not isinstance(data, dict) or set(data) - {"rules", "ignore_paths"}:
        raise ValueError("Config must be a mapping with only rules and ignore_paths keys.")
    rules = data.get("rules", {})
    if not isinstance(rules, dict):
        raise ValueError("Config rules must be a mapping.")
    for rule_id, options in rules.items():
        if rule_id not in RULE_IDS or not isinstance(options, dict) or set(options) - {"enabled", "severity"}:
            raise ValueError(f"Invalid configuration for rule {rule_id}.")
        if "enabled" in options and not isinstance(options["enabled"], bool):
            raise ValueError(f"{rule_id}.enabled must be a boolean.")
        if "severity" in options and options["severity"] not in SEVERITIES:
            raise ValueError(f"{rule_id}.severity must be one of: {sorted(SEVERITIES)}.")
    ignored = data.get("ignore_paths", [])
    if not isinstance(ignored, list) or not all(isinstance(item, str) for item in ignored):
        raise ValueError("Config ignore_paths must be a list of glob strings.")
    return {"rules": rules, "ignore_paths": ignored}

def apply_config(findings: list[Finding], config: dict[str, Any]) -> list[Finding]:
    result = []
    for finding in findings:
        options = config["rules"].get(finding.rule_id, {})
        if options.get("enabled", True) is False:
            continue
        normalized_file = finding.file.replace("\\\\", "/")\n        if any(\n            fnmatch(normalized_file, pattern.replace("\\\\", "/"))\n            or fnmatch("/" + normalized_file, pattern.replace("\\\\", "/"))\n            for pattern in config["ignore_paths"]\n        ):
            continue
        result.append(replace(finding, severity=options.get("severity", finding.severity)))
    return result

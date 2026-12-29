""""Validated YAML configuration for rule overrides and path exclusions."""
from dataclasses import replace
from fnmatch import fnmatch
from pathlib import Path
from typing import Any
import yaml

from .rules import Finding

SEVERITIES = {"info", "warning", "high", "critical"}
RULE_IDS = {f"WS{i:03d}" for i in range(1, 10)}


class UniqueConfigLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate explicit mapping keys."""


def _construct_unique_mapping(loader, node, deep=False):
    explicit_keys = set()
    for key_node, _ in node.value:
        if key_node.tag == "tag:yaml.org,2002:merge":
            continue
        key = loader.construct_object(key_node, deep=deep)
        if key in explicit_keys:
            raise yaml.constructor.ConstructorError(
                "while constructing a configuration mapping",
                node.start_mark,
                f"duplicate configuration key: {key}",
                key_node.start_mark,
            )
        explicit_keys.add(key)
    loader.flatten_mapping(node)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


UniqueConfigLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


def load_config(path: Path) -> dict[str, Any]:
    try:
        data = yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueConfigLoader)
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
        if "severity" in options:
            severity = options["severity"]
            if not isinstance(severity, str) or severity not in SEVERITIES:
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
        normalized_file = finding.file.replace("\\\\", "/")
        if any(
            fnmatch(normalized_file, pattern.replace("\\\\", "/"))
            or fnmatch("/" + normalized_file, pattern.replace("\\\\", "/"))
            for pattern in config["ignore_paths"]
        ):
            continue
        result.append(replace(finding, severity=options.get("severity", finding.severity)))
    return result

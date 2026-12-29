"""Workflow discovery, parsing, and security analysis."""
from pathlib import Path
from dataclasses import replace
import re
from typing import Any, Optional
import yaml


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate mapping keys."""


def _construct_unique_mapping(loader, node, deep=False):
    # Merge keys may legitimately provide defaults that explicit keys override.
    # Detect duplicates only among keys written directly in this mapping.
    explicit_keys = set()
    for key_node, _ in node.value:
        if key_node.tag == "tag:yaml.org,2002:merge":
            continue
        key = loader.construct_object(key_node, deep=deep)
        if key in explicit_keys:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"duplicate YAML key: {key}",
                key_node.start_mark,
            )
        explicit_keys.add(key)
    loader.flatten_mapping(node)
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)
from yaml.nodes import MappingNode, ScalarNode, SequenceNode
from .rules import Finding, analyze_workflow

def discover_workflows(target: Path, exclude_dirs=None) -> list[Path]:
    if target.is_file():
        return [target] if target.suffix.lower() in {".yml", ".yaml"} else []
    if not target.is_dir():
        raise FileNotFoundError(f"Path does not exist: {target}")
    ignored_directories = {".git", ".venv", "venv", "node_modules", "vendor", "__pycache__"} | set(exclude_dirs or [])
    return sorted(
        p for p in target.rglob("*")
        if p.is_file()
        and p.suffix.lower() in {".yml", ".yaml"}
        and not ignored_directories.intersection(p.parts)
    )

def _source_mark(root, location: str):
    if root is None:
        return None
    node = root
    tokens = re.findall(r"[^.\[\]]+|\[\d+\]", location)
    for token in tokens:
        if token.startswith("["):
            if not isinstance(node, SequenceNode):
                return None
            index = int(token[1:-1])
            if index >= len(node.value):
                return None
            node = node.value[index]
        else:
            if not isinstance(node, MappingNode):
                return None
            match = next((value for key, value in node.value
                          if isinstance(key, ScalarNode) and key.value == token), None)
            if match is None:
                return None
            node = match
    return node if node is not None else None


def scan_file(path: Path, action_lock: Optional[dict[str, str]] = None) -> list[Finding]:
    try:
        source = path.read_text(encoding="utf-8")
        document: Any = yaml.load(source, Loader=UniqueKeyLoader)
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ValueError(f"Cannot read workflow {path}: {exc}") from exc
    if not isinstance(document, dict):
        raise ValueError(f"Workflow must contain a YAML mapping: {path}")
    findings = analyze_workflow(document, str(path), action_lock=action_lock)
    root = yaml.compose(source, Loader=UniqueKeyLoader)
    located = []
    for finding in findings:
        node = _source_mark(root, finding.location)
        mark = node.start_mark if node else None
        end_mark = node.end_mark if node else None
        located.append(replace(
            finding,
            start_line=mark.line + 1 if mark else None,
            start_column=mark.column + 1 if mark else None,
            end_line=end_mark.line + 1 if end_mark else None,
            end_column=end_mark.column + 1 if end_mark else None,
        ))
    return located

def scan(target: Path, exclude_dirs=None, action_lock: dict[str, str] | None = None) -> list[Finding]:
    files = discover_workflows(target, exclude_dirs=exclude_dirs)
    if not files:
        raise ValueError(f"No .yml or .yaml workflow files found in {target}")
    findings: list[Finding] = []
    for path in files:
        findings.extend(scan_file(path, action_lock=action_lock))
    return findings

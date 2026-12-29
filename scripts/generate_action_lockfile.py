#!/usr/bin/env python3
"""Generate a reviewable action SHA lockfile from already pinned workflows."""
import argparse
import json
from pathlib import Path
import re
import sys

import yaml

from workflow_sentinel.lockfile import valid_dependency_name

SHA = re.compile(r"^[0-9a-f]{40}$", re.IGNORECASE)


def collect(path: Path) -> dict[str, str]:
    actions: dict[str, str] = {}
    for workflow in sorted(path.rglob("*.yml")) + sorted(path.rglob("*.yaml")):
        data = yaml.safe_load(workflow.read_text(encoding="utf-8")) or {}
        jobs = data.get("jobs", {}) if isinstance(data, dict) else {}
        for job in jobs.values() if isinstance(jobs, dict) else []:
            if not isinstance(job, dict):
                continue
            refs = [job.get("uses")]
            steps = job.get("steps", [])
            if isinstance(steps, list):
                refs.extend(step.get("uses") for step in steps if isinstance(step, dict))
            for uses in refs:
                if not isinstance(uses, str) or uses.startswith("./") or "@" not in uses:
                    continue
                name, ref = uses.rsplit("@", 1)
                if not SHA.fullmatch(ref):
                    continue
                if not valid_dependency_name(name):
                    raise ValueError(f"Invalid dependency path in workflow {workflow}: {name!r}")
                previous = actions.get(name)
                if previous and previous.lower() != ref.lower():
                    raise ValueError(f"Conflicting pinned SHAs for {name}: {previous} and {ref}")
                actions[name] = ref.lower()
    return dict(sorted(actions.items()))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Directory containing workflow YAML files")
    parser.add_argument("-o", "--output", type=Path, default=Path("action-lockfile.json"))
    args = parser.parse_args(argv)
    if not args.path.is_dir():
        parser.error(f"not a directory: {args.path}")
    try:
        actions = collect(args.path)
        args.output.write_text(
            json.dumps({"version": 1, "actions": actions}, indent=2) + "\n",
            encoding="utf-8",
        )
    except (OSError, UnicodeError, yaml.YAMLError, ValueError) as exc:
        print(f"Cannot generate lockfile: {exc}", file=sys.stderr)
        return 2
    print(f"Wrote {len(actions)} pinned references to {args.output}")
    print("Review every entry before using the lockfile; mutable refs were skipped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Command-line interface with text, JSON, and SARIF output."""
import argparse
import json
from pathlib import Path
import sys
from . import __version__
from .scanner import scan
from .baseline import filter_new_findings, load_baseline, write_baseline
from .config import apply_config, load_config
from .lockfile import load_lockfile
from .rules import RULE_CATALOG
SEVERITY = {"info": 0, "warning": 1, "high": 2, "critical": 3}


def _sarif_level(severity: str) -> str:
    return {"info": "note", "warning": "warning", "high": "error", "critical": "error"}[severity]


def to_sarif(findings, *, execution_successful: bool = True, notifications=None):
    rules, results = {}, []
    for finding in findings:
        level = _sarif_level(finding.severity)
        rules[finding.rule_id] = {
            "id": finding.rule_id,
            "shortDescription": {"text": finding.rule_id},
            "fullDescription": {"text": finding.message},
            "helpUri": "https://github.com/Kruptan/Mazino/blob/main/docs/rule-catalog.md",
            "defaultConfiguration": {"level": level},
        }
        results.append({
            "ruleId": finding.rule_id,
            "level": level,
            "message": {"text": finding.message},
            "locations": [{
                "physicalLocation": {
                    "artifactLocation": {"uri": finding.file.replace("\\", "/")},
                    "region": {
                        **({"startLine": finding.start_line} if finding.start_line else {}),
                        **({"startColumn": finding.start_column} if finding.start_column else {}),
                        **({"endLine": finding.end_line} if finding.end_line else {}),
                        **({"endColumn": finding.end_column} if finding.end_column else {}),
                    },
                }
            }],
            "properties": {"severity": finding.severity, "location": finding.location},
        })
    invocation = {"executionSuccessful": execution_successful}
    if notifications:
        invocation["toolExecutionNotifications"] = [
            {"level": "error", "message": {"text": str(message)}}
            for message in notifications
        ]
    return {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [{
            "tool": {"driver": {"name": "workflow-sentinel", "version": __version__, "rules": list(rules.values())}},
            "results": results,
            "invocations": [invocation],
        }],
    }
def build_parser():
    parser = argparse.ArgumentParser(prog="workflow-sentinel", description="Scan GitHub Actions workflows for common security footguns.")
    parser.add_argument("path", nargs="?", default=".github/workflows")
    parser.add_argument("--format", choices=("text", "json", "sarif"), default="text")
    parser.add_argument("--output", help="Write results to a file instead of stdout.")
    parser.add_argument("--exclude-dir", action="append", default=[], metavar="NAME", help="Directory name to skip during recursive discovery (repeatable).")
    parser.add_argument("--fail-on", choices=tuple(SEVERITY), default="warning")
    parser.add_argument("--baseline", help="Ignore findings already recorded in a JSON baseline.")
    parser.add_argument("--write-baseline", help="Write the current findings to a JSON baseline file.")
    parser.add_argument("--config", help="Load YAML rule overrides and ignored path globs.")
    parser.add_argument("--lockfile", help="Validate external action and reusable workflow references against a SHA lockfile.")
    parser.add_argument("--list-rules", action="store_true", help="Print the machine-readable rule catalog as JSON and exit.")
    parser.add_argument("--version", action="version", version=__version__)
    return parser
def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.list_rules:
        print(json.dumps(RULE_CATALOG, indent=2))
        return 0
    try:
        findings = scan(Path(args.path), exclude_dirs=args.exclude_dir, action_lock=load_lockfile(Path(args.lockfile)) if args.lockfile else None)
        if args.write_baseline:
            write_baseline(Path(args.write_baseline), findings)
        if args.baseline:
            findings = filter_new_findings(findings, load_baseline(Path(args.baseline)))
        if args.config:
            findings = apply_config(findings, load_config(Path(args.config)))
    except (ValueError, FileNotFoundError) as exc:
        if args.format == "sarif":
            output = json.dumps(to_sarif([], execution_successful=False, notifications=[str(exc)]), indent=2)
            if args.output:
                try:
                    Path(args.output).write_text(output + "\n", encoding="utf-8")
                except OSError as write_error:
                    print(f"Cannot write output {args.output}: {write_error}", file=sys.stderr)
                    return 2
            else:
                print(output)
        else:
            print(str(exc), file=sys.stderr)
        return 2
    if args.format == "json":
        output = json.dumps([item.to_dict() for item in findings], indent=2)
    elif args.format == "sarif":
        output = json.dumps(to_sarif(findings), indent=2)
    elif findings:
        output = "\n".join(f"{f.severity.upper():8} {f.rule_id} {f.file}:{f.location} — {f.message}" for f in findings)
    else:
        output = "No workflow security findings."
    if args.output:
        try:
            Path(args.output).write_text(output + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"Cannot write output {args.output}: {exc}", file=sys.stderr)
            return 2
    else:
        print(output)
    threshold = SEVERITY[args.fail_on]
    return 1 if any(SEVERITY[item.severity] >= threshold for item in findings) else 0
if __name__ == "__main__":
    raise SystemExit(main())

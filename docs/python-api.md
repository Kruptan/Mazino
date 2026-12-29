# Python API stability

The package root exposes the supported minimal API:

- workflow_sentinel.__version__
- workflow_sentinel.Finding
- workflow_sentinel.analyze_workflow(workflow, filename, action_lock=None)
- workflow_sentinel.scan(target, exclude_dirs=None, action_lock=None)

Finding is an immutable dataclass. Its stable fields are rule_id, severity, message, file, location, start_line, start_column, end_line, and end_column. Source coordinates may be None when the parser cannot associate a logical finding location with a YAML node.

The CLI remains the recommended interface for command-line and CI use. The lower-level modules workflow_sentinel.scanner, workflow_sentinel.rules, workflow_sentinel.config, workflow_sentinel.baseline, and workflow_sentinel.lockfile are available for advanced integrations, but only the package-root exports and the Finding fields listed above are covered by the minimal compatibility contract.

## Compatibility policy

- Additive optional fields and keyword-only options may be introduced with documentation and tests.
- Removing or renaming a package-root export or a Finding field requires a documented compatibility decision.
- Internal helpers and underscore-prefixed names are not public API.
- CLI output formats and exit codes are governed separately by the output contract documentation.

# Contributing

Thanks for helping improve workflow-sentinel.

## Local setup

```bash
python -m pip install -e '.[dev]'
pytest
```

## Before opening a pull request

1. Keep changes focused and explain the security scenario they address.
2. Add or update tests for behavior changes.
3. Update the README when a CLI option or supported check changes.
4. Avoid reporting a security issue as exploitable without explaining the required conditions.

## Adding a detection rule

- Give the rule a stable `WS###` identifier.
- Prefer actionable messages that identify the affected workflow location.
- Include a positive test and a negative test to limit false positives.
- Document known limitations when syntax cannot be analyzed reliably.

## Pull request checklist

- [ ] Tests pass locally.
- [ ] New behavior has test coverage.
- [ ] Documentation is updated where needed.
- [ ] Findings are phrased as guidance, not unsupported claims.


## Architecture and rule development

Read the [architecture overview](docs/architecture.md), [pipeline diagram](docs/architecture-flow.md), and [rule authoring guide](docs/adding-rules.md) before changing scanner internals or adding a WS rule.

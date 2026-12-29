# workflow-sentinel

A practical security scanner for GitHub Actions workflows.

```bash
python -m pip install .
workflow-sentinel .github/workflows
workflow-sentinel .github/workflows --format sarif --output results.sarif
workflow-sentinel . --exclude-dir fixtures --exclude-dir generated
```

## Checks
- Missing or overly broad workflow permissions.
- Actions referenced by mutable tags instead of immutable commit SHAs.
- Dangerous `pull_request_target` workflows that check out pull-request refs.
- Untrusted event fields interpolated directly into shell `run:` blocks.
- Checkout steps that persist repository credentials.

Findings are conservative hints, not proof of exploitability. Review each result in context.

## Output
Human-readable text by default; also supports JSON and SARIF for CI/code-scanning integrations.

## Development
```bash
python -m pip install -e '.[dev]'
pytest
```

MIT licensed.

## GitHub Action

Use the composite action from a reviewed immutable revision:

```yaml
- uses: Kruptan/Mazino@<full-commit-sha>
  with:
    path: .github/workflows
    fail-on: warning
```

Inputs: `path` selects the workflow file or directory, `fail-on` controls the failure threshold, and `exclude-dir` may be repeated through the CLI or supplied as the action's optional input. Review the scanner's findings before treating them as proof of exploitability.

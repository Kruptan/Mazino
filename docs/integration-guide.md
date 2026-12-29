# Integration guide

## GitHub Action

Use the composite action from a reviewed commit SHA (replace the placeholder with the full SHA you have verified):

```yaml
- uses: Kruptan/Mazino@<full-commit-sha>
  with:
    path: .github/workflows
    fail-on: warning
```

For a checkout of this repository in the same workspace, a local action reference is also possible:

```yaml
- uses: ./
  with:
    path: .github/workflows
```

The action installs the Python package and runs the scanner. It does not upload SARIF automatically; use the CLI's `--format sarif --output results.sarif` and a separate upload step when code-scanning integration is required.

## pre-commit

Add the repository as a local hook source and pin it to a reviewed revision:

```yaml
repos:
  - repo: https://github.com/Kruptan/Mazino
    rev: <reviewed-commit-sha>
    hooks:
      - id: workflow-sentinel
```

The hook targets YAML files under `.github/workflows/`. Install pre-commit and run `pre-commit install` to enable it locally.

## Choosing a failure threshold

The default threshold is `warning`. Use `high` or `critical` when a repository wants lower-severity findings to remain informational while still failing on more serious risks. Review findings before making them release blockers.

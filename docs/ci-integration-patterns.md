# CI integration patterns

`workflow-sentinel` can run as a normal Python CLI or as a composite GitHub Action. Keep the scanner's own permissions narrow and make the failure threshold an explicit policy choice.

## Pull request checks

```yaml
name: Workflow security
on:
  pull_request:
    paths:
      - '.github/workflows/**'
      - '.workflow-sentinel.yml'
      - 'action-lockfile.json'
jobs:
  scan:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: Kruptan/Mazino@<reviewed-full-commit-sha>
        with:
          path: .github/workflows
          fail-on: warning
```

Replace the example action reference with a reviewed full commit SHA. The scanner reports findings; the selected `fail-on` threshold determines whether the command exits unsuccessfully.

## SARIF upload

```yaml
- name: Scan workflows
  run: workflow-sentinel .github/workflows --format sarif --output workflow-sentinel.sarif
- name: Upload SARIF
  uses: github/codeql-action/upload-sarif@<reviewed-full-commit-sha>
  with:
    sarif_file: workflow-sentinel.sarif
```

Use the repository's normal permissions and retention policies for uploaded artifacts. Do not grant write permissions to the scanner job unless a separate integration requires them.

## Baseline-aware rollout

Generate a reviewed baseline, commit it, then run scans with `--baseline`. Review baseline changes as security-sensitive policy changes; a baseline should not become a permanent suppression mechanism.

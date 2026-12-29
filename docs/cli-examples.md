# CLI examples

Scan the default workflow directory:

```bash
workflow-sentinel
```

Scan a single workflow or another directory:

```bash
workflow-sentinel .github/workflows/release.yml
workflow-sentinel ./automation
```

Write JSON or SARIF reports:

```bash
workflow-sentinel .github/workflows --format json --output findings.json
workflow-sentinel .github/workflows --format sarif --output findings.sarif
```

Choose the severity threshold that should fail the command:

```bash
workflow-sentinel .github/workflows --fail-on high
```

Exit codes: 0 means no finding met the selected threshold, 1 means a finding
met it, and 2 means the input could not be scanned.

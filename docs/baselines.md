# Finding baselines

Use a baseline to adopt workflow-sentinel in a repository that already has findings without making every existing result fail CI.

Generate a snapshot:

```bash
workflow-sentinel .github/workflows --format json --write-baseline .workflow-sentinel-baseline.json
```

Then scan only for newly introduced findings:

```bash
workflow-sentinel .github/workflows --baseline .workflow-sentinel-baseline.json --fail-on warning
```

The versioned JSON baseline stores stable SHA-256 fingerprints derived from rule ID, file path, and finding location. A finding moved to a different location is treated as new. Review and regenerate the baseline deliberately when existing workflow risks have been fixed or intentionally accepted; do not use a baseline as a substitute for remediation.


## Portable workflow paths

The CLI scanner records workflow locations relative to the repository root (for example, `.github/workflows/ci.yml`) rather than embedding the absolute checkout directory. This keeps version-1 finding fingerprints stable when the same repository is scanned from different temporary or CI workspace paths. Direct calls to the lower-level scan_file helper may still use the supplied path unless a display filename is provided.

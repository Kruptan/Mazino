# Rule configuration

Pass a YAML configuration file with `--config` to disable individual rules, override finding severity, or ignore matching workflow paths.

```bash
workflow-sentinel .github/workflows --config workflow-sentinel.yml --fail-on high
```

Example:

```yaml
rules:
  WS003:
    severity: high
  WS005:
    enabled: false
ignore_paths:
  - ".github/workflows/legacy/**"
```

Only known rule IDs and the `enabled` / `severity` options are accepted. Severity values are `info`, `warning`, `high`, and `critical`. Invalid configuration stops the scan with an actionable error. Ignored paths use glob matching against the workflow path.


## Severity values

Rule severity overrides accept exactly four lowercase strings: `info`, `warning`, `high`, and `critical`. Values are case-sensitive. Numbers, booleans, nulls, sequences, and mappings are rejected with a configuration error; they are never coerced to strings.

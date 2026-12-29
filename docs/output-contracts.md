# Output contracts

The CLI supports three output formats. Select the format explicitly in automation so downstream consumers do not depend on presentation defaults.

## Text

Text output is intended for terminal and CI logs. Each finding includes severity, rule ID, file, location, and a short message. An empty result prints `No workflow security findings.`

## JSON

`--format json` emits a JSON array. Each item is the serialized `Finding` record and includes:

- `rule_id`, `severity`, and `message`
- `file` and logical `location`
- optional `start_line`, `start_column`, `end_line`, and `end_column`

Consumers should tolerate optional source coordinates being `null`.

## SARIF

`--format sarif` emits SARIF 2.1.0 with a tool driver, rule metadata, result messages, artifact URIs, and source regions when available. SARIF levels map from scanner severities as follows:

| Scanner severity | SARIF level |
| --- | --- |
| `info` | `note` |
| `warning` | `warning` |
| `high` | `error` |
| `critical` | `error` |

Treat SARIF as a machine-readable report, not as a guarantee that a finding is exploitable. Preserve the original rule ID and severity properties when transforming results.


## SARIF invocation metadata

Each SARIF run includes an invocation record. Successful scans set `executionSuccessful` to true. When a scan fails before findings can be produced, the CLI still emits a SARIF document when SARIF output was requested: the invocation is marked unsuccessful and the scan-level error is represented as a `toolExecutionNotifications` error. Findings remain in `results`; they are not duplicated as execution notifications.

# Contributor architecture overview

workflow-sentinel is organized as a static pipeline. The CLI coordinates input loading and output policy; the scanner discovers and parses YAML; the rule engine evaluates workflow mappings; formatters serialize findings.

## Runtime flow

1. The CLI parses arguments and loads optional lockfile, baseline, and configuration inputs.
2. Scanner discovery selects YAML files and applies excluded-directory names.
3. Each file is parsed with a safe loader that rejects duplicate explicit keys.
4. Source marks are mapped back to logical finding locations.
5. Local reusable workflow calls are traversed within the repository boundary, with visited-path tracking.
6. Rule evaluation emits structured Finding records.
7. Suppression processing removes valid matches and retains malformed, expired, or unused suppression diagnostics.
8. The CLI writes a baseline snapshot when requested, filters known findings, applies configuration overrides, formats text/JSON/SARIF, and evaluates the fail-on threshold.

## Module map

| Module | Responsibility | Typical change |
| --- | --- | --- |
| cli.py | Argument parsing, pipeline order, exit codes, output serialization | CLI flags, output contracts |
| scanner.py | YAML parsing, discovery, source marks, local reusable traversal, suppressions | Input edge cases, path traversal |
| rules.py | WS001–WS009 detection and rule catalog | Security pattern and false-positive tuning |
| config.py | YAML config validation and finding overrides | Severity and ignore-path policy |
| lockfile.py | Action SHA lockfile validation | Dependency identity and SHA contracts |
| baseline.py | Finding fingerprints and baseline I/O | Stable finding identity and baseline compatibility |

## Tests

Tests are grouped by behavior rather than by implementation detail: CLI contract tests, scanner/parser tests, rule-focused tests, and format/baseline/config/lockfile tests. Prefer focused regression tests that describe the security condition and a nearby safe case. The full suite is run by CI across the supported Python matrix.

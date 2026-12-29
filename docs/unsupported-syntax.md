# Unsupported GitHub Actions syntax policy

workflow-sentinel is a static analyzer. It does not evaluate GitHub expressions, expand matrices, download remote workflows, or emulate the Actions runtime. A result that cannot be established from checked-in YAML is not silently treated as a verified safe dependency.

## Dependency references

| Syntax | Scanner behavior | Reason |
| --- | --- | --- |
| Literal external reference pinned to a full SHA | Checked by WS003 and, when enabled, WS007 | Repository and ref are statically available. |
| Literal external reference using a tag or branch | WS003 warning | A mutable ref is not an immutable dependency identity. |
| Expression in a uses field | Unsupported and not resolved | GitHub selects the final dependency at runtime. |
| Matrix expression used to construct a dependency | Unsupported and not expanded | The scanner does not execute matrix expansion or expression evaluation. |
| Local reusable workflow path | Resolved within the repository | Local paths can be checked without network access. |
| Remote reusable workflow with a literal ref | Checked as a static reference only | Remote workflow contents are not fetched or recursively analyzed. |

## Malformed structures

A job value that is not a mapping is ignored by rule evaluation. A steps value that is not a list is not traversed. Individual step values that are not mappings do not produce action or shell findings. Invalid YAML and a top-level non-mapping document are scan errors, not clean scans.

These boundaries are deliberate: malformed or dynamic structures must not be described as successfully analyzed. Review them in the GitHub Actions context or rewrite them into statically inspectable YAML.

## Reporting policy

- Detected means the scanner found a supported pattern and emitted a finding.
- Unsupported means the syntax requires runtime evaluation or remote resolution outside the scanner's scope.
- Ignored malformed shape means YAML parsed but the relevant node did not have the expected mapping/list shape.
- Scan error means the input could not be parsed or did not represent a workflow mapping.

A clean report is limited to supported, inspected syntax. It is not a guarantee that every dynamic workflow path is safe.

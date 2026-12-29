# Troubleshooting

## No workflow files found

The scanner accepts a YAML workflow file or a directory containing `.yml` or `.yaml` files. Check the supplied path and ensure generated or excluded directories are not the only locations containing workflows.

## Workflow cannot be read

The scanner reports file-system, text-decoding, and YAML parsing failures as an actionable error. Confirm that the file is UTF-8, readable by the current process, and valid YAML. Duplicate explicit YAML mapping keys are rejected rather than silently overwritten.

## Configuration rejected

Configuration files must be YAML mappings containing only `rules` and `ignore_paths`. Rule IDs must exist in the current catalog; `enabled` must be a boolean and `severity` must be one of `info`, `warning`, `high`, or `critical`.

## Lockfile rejected

The action lockfile is JSON with `version: 1` and an `actions` mapping. Each entry must map a non-empty dependency name to a full 40-character hexadecimal commit SHA. Duplicate JSON keys are rejected.

## Exit status

- `0`: no finding reached the configured `--fail-on` threshold.
- `1`: at least one finding reached the threshold.
- `2`: input, configuration, baseline, lockfile, or output handling failed.

A non-zero result does not by itself prove exploitability. Review each finding in the context of the workflow's triggers, permissions, and execution path.

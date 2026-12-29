# workflow-sentinel

A practical static security scanner for GitHub Actions workflow YAML.

Install and scan:

```bash
python -m pip install .
workflow-sentinel .github/workflows
```

The scanner checks token permissions, mutable action references, unsafe use of untrusted event data, privileged pull-request checkouts, and checkout credential persistence.

Use JSON or SARIF output for automation, and treat findings as review guidance rather than proof of exploitability. See the [security model](security-model.md), [rule catalog](rule-catalog.md), [rule coverage matrix](rule-coverage-matrix.md), [configuration guide](configuration.md), [baseline guide](baselines.md), and [CLI examples](cli-examples.md).


Release maintainers should use the [maintainer release checklist](maintainer-release-checklist.md), [release evidence guide](release-evidence.md), and [workflow map](release-workflow-map.md).


Python integrations should start with the [public Python API stability guide](python-api.md). The package-root exports and Finding fields documented there form the minimal compatibility contract.

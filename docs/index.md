# workflow-sentinel

A practical static security scanner for GitHub Actions workflow YAML.

Install and scan:

```bash
python -m pip install .
workflow-sentinel .github/workflows
```

The scanner checks token permissions, mutable action references, unsafe use of untrusted event data, privileged pull-request checkouts, and checkout credential persistence.

Use JSON or SARIF output for automation, and treat findings as review guidance rather than proof of exploitability. See the [security model](security-model.md), [rule catalog](rule-catalog.md), [configuration guide](configuration.md), [baseline guide](baselines.md), and [CLI examples](cli-examples.md).

Operational references: [CI integration patterns](ci-integration-patterns.md), [output contracts](output-contracts.md), [suppression policy](suppression-policy.md), [troubleshooting](troubleshooting.md), and the [maintainer release checklist](maintainer-release-checklist.md).

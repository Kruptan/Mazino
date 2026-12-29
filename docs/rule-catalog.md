# Rule catalog

| ID | Severity | What it checks | Typical remediation |
| --- | --- | --- | --- |
| WS001 | warning | No explicit token permissions are configured. | Declare the minimum required permissions. |
| WS002 | warning/high | Workflow or job permissions include broad write access. | Replace broad grants with narrowly scoped permissions. |
| WS003 | warning | An action reference is not pinned to a full commit SHA. | Pin the action to a reviewed 40-character commit SHA. |
| WS004 | high | Untrusted GitHub event data is interpolated directly into a shell script. | Pass the value through an environment variable and validate it. |
| WS005 | warning | Checkout persists repository credentials. | Set persist-credentials: false when Git authentication is not needed. |
| WS006 | critical | A privileged pull_request_target job checks out a pull-request ref. | Do not execute untrusted pull-request code in a privileged workflow. |
| WS007 | high | An external action or reusable workflow is missing from the lockfile or does not match its approved SHA. | Add the exact repository path and reviewed 40-character SHA to the lockfile. |\n| WS008 | warning | A suppression directive is malformed, expired, or unused. | Correct or remove it; suppressions require a non-empty reason and valid ISO expiry date. |
| WS009 | high | A local reusable workflow reference cannot be resolved within the repository. | Correct the relative path and keep the target under .github/workflows. |

Severity is a triage aid, not a guarantee of exploitability. See security-model.md for assumptions and limitations.


## Machine-readable catalog

Export the current rule metadata as JSON:

```bash
workflow-sentinel --list-rules
```

The configuration JSON Schema is published at [schemas/config.schema.json](config.schema.json). The exported catalog is generated from the rule metadata registered in the package.

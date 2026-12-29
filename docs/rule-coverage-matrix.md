# Rule coverage and threat-model mapping

This matrix connects the implemented rule catalog to its intended security signal and current regression coverage. It is a traceability aid, not a claim of complete GitHub Actions security coverage. Read the [security model](security-model.md) before treating a missing finding as evidence of safety.

| Rule | Threat / workflow context | Signal and assumption | Known blind spots | Regression coverage |
| --- | --- | --- | --- | --- |
| WS001 | Excessive or implicit `GITHUB_TOKEN` authority across workflow triggers. | Warns when neither workflow nor any job declares permissions. Assumes explicit least-privilege declarations improve reviewability. | Does not calculate GitHub's effective defaults, organization policy, or inherited permissions across reusable-workflow calls. | [test_rules_permissions.py](../tests/test_rules_permissions.py), [test_permission_case_normalization.py](../tests/test_permission_case_normalization.py) |
| WS002 | Jobs or workflows with broad write-capable token scopes. | Reports `write-all` as high and explicit write scopes as warning. | Does not determine whether a particular write scope is necessary, reachable, or inherited from a caller. | [test_rules_permissions.py](../tests/test_rules_permissions.py), [test_rules_edge_cases.py](../tests/test_rules_edge_cases.py) |
| WS003 | Third-party actions and reusable workflows referenced through mutable tags or branches. | Warns when an external `uses` reference is not pinned to a full 40-character commit SHA. | Does not fetch remote repositories, verify publisher identity, or assess the contents or provenance of a pinned commit. | [test_action_sha_refs.py](../tests/test_action_sha_refs.py), [test_lockfile.py](../tests/test_lockfile.py) |
| WS004 | Untrusted pull-request, issue, comment, review, or commit data interpolated into shell scripts. | Flags selected `github.event` fields and ref metadata when directly present in `run` text. | Expression matching is not a shell interpreter; it cannot prove exploitability, follow arbitrary variables, or cover every event field and indirect data flow. | [test_rules_untrusted_context.py](../tests/test_rules_untrusted_context.py), [test_untrusted_context_casefold.py](../tests/test_untrusted_context_casefold.py) |
| WS005 | Repository credentials persisted by checkout into later workflow steps. | Warns when checkout does not explicitly set `persist-credentials: false`. | Cannot determine whether later steps require Git authentication or whether credentials are exposed at runtime. | [test_rules_checkout.py](../tests/test_rules_checkout.py), [test_checkout_false_string.py](../tests/test_checkout_false_string.py) |
| WS006 | Privileged `pull_request_target` workflows checking out an untrusted pull-request ref. | Reports a critical signal when the trigger and recognized checkout ref pattern occur in the same job. | Does not model every checkout expression, subsequent execution path, token scope, or event-specific GitHub behavior. | [test_rules_checkout.py](../tests/test_rules_checkout.py), [test_rules_edge_cases.py](../tests/test_rules_edge_cases.py) |
| WS007 | Dependency drift between workflow references and an approved action lockfile. | Reports missing or mismatched lockfile entries for external actions and reusable workflows. | Does not prove that the approved SHA is benign, maintained, or from the expected publisher; it validates local consistency only. | [test_lockfile.py](../tests/test_lockfile.py), [test_lockfile_duplicate_keys.py](../tests/test_lockfile_duplicate_keys.py) |
| WS008 | Stale or malformed inline risk exceptions. | Reports malformed, expired, or unmatched suppression directives with a rule ID, reason, and ISO expiry. | Does not implement an approval workflow, ownership model, or external audit log for exception decisions. | [test_expiring_suppressions.py](../tests/test_expiring_suppressions.py) |
| WS009 | Local reusable workflow references that are missing or escape the repository root. | Resolves supported local paths under `.github/workflows` and reports unresolved targets. | Does not fetch or expand remote reusable workflows, resolve dynamic expressions, or model complete caller/callee permission semantics. | [test_local_reusable_workflows.py](../tests/test_local_reusable_workflows.py), [test_local_workflow_path_escape.py](../tests/test_local_workflow_path_escape.py), [test_nested_local_workflows.py](../tests/test_nested_local_workflows.py) |

## Explicitly out of scope

The current scanner does not attempt to detect or prove:

- Malicious behavior inside third-party action implementations or compromised runner images.
- Secret exfiltration and arbitrary data-flow paths across steps, jobs, artifacts, or external services.
- Complete shell-language injection, arbitrary GitHub expression evaluation, or all untrusted event fields.
- OIDC trust-policy mistakes, cloud IAM misconfiguration, organization/enterprise policy, or runtime token behavior.
- Vulnerabilities in remote reusable workflows or transitive dependencies that are not present as local workflow YAML.
- Build artifact poisoning, compromised package registries, or provenance authenticity of a pinned dependency.

Coverage changes when rules or tests change. Update this matrix alongside new rule IDs and material changes to a rule's assumptions.

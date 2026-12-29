# Security model and limitations

workflow-sentinel is a lightweight static analyzer for GitHub Actions workflow YAML. It highlights common configuration risks; it does not prove that a workflow is exploitable or safe.

## Threat assumptions

The checks focus on risks that arise when workflows process untrusted pull-request or issue data, run third-party actions, or receive broad GITHUB_TOKEN permissions. Treat findings as prompts for review in the context of the repository's trust boundaries.

## Analysis limitations

- YAML is parsed into data; expressions are not evaluated. Local reusable workflows under `.github/workflows` are followed, but remote reusable workflows are not fetched or expanded.
- The scanner does not model every GitHub event, effective permission inheritance across reusable-workflow boundaries, action implementation, or shell.
- A missing finding is not evidence that a workflow is secure.
- Some findings are intentionally conservative and may require human review.

## Rule-to-threat traceability

The [rule coverage matrix](rule-coverage-matrix.md) maps every implemented WS rule to its threat context, assumptions, known blind spots, and regression-test modules. Keep that matrix synchronized when adding or materially changing a rule.

## Recommended response

1. Set explicit least-privilege permissions at workflow or job level.
2. Pin third-party actions to reviewed full commit SHAs.
3. Pass untrusted event values through environment variables and validate them in scripts.
4. Disable persisted checkout credentials when later steps do not need Git authentication.
5. Avoid checking out untrusted pull-request code in privileged pull_request_target workflows.

Run the scanner in CI and review findings before treating them as release blockers. Use --fail-on to choose a severity threshold appropriate to the repository.

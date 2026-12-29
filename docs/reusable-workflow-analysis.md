# Reusable workflow analysis

workflow-sentinel inspects the reference on a reusable-workflow job:

```yaml
jobs:
  deploy:
    uses: acme/platform/.github/workflows/deploy.yml@main
    permissions:
      contents: read
```

A branch or tag reference is reported as WS003 because it can move. Prefer a reviewed full 40-character commit SHA.

The scanner does not fetch or expand remote workflow files. It therefore cannot inspect the called workflow's internal jobs, actions, or additional permission requirements. It also does not calculate effective permissions across caller and callee. GitHub constrains the called workflow to the caller's available token permissions, but teams should still review both workflows and grant only the scopes each needs.

Use a SHA pin for the called workflow, review changes before updating that pin, and treat the caller's `permissions` block as the upper bound for the called workflow.


## Local reusable workflows

When scanning a workflow file or directory, the scanner follows local calls under `.github/workflows` and analyzes the referenced workflow as well. Missing or out-of-repository local references are reported as WS009. A visited-path set prevents recursive calls from causing infinite traversal.

This first iteration analyzes caller and callee findings independently. Effective permission inheritance and cross-file call-chain reporting remain future work.

## Analysis contract and safety boundary

Local references are resolved relative to the repository root and must remain inside that root. Missing targets and path traversal attempts are reported as WS009; the scanner does not follow a path that escapes the repository. A visited-path set ensures that nested and recursive local calls terminate and each workflow file is analyzed at most once per scan.

The current implementation analyzes each local workflow's rules independently. It does not yet calculate effective permissions across caller/callee boundaries or attach a complete call chain to findings. Normal local scanning performs no network requests. Remote reusable workflows remain reference-only: they are not fetched or expanded.

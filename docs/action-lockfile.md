# Action SHA lockfile

Create a JSON lockfile that maps each external action or reusable workflow path to its reviewed full commit SHA:

```json
{
  "version": 1,
  "actions": {
    "actions/checkout": "11d5960a326750d5838078e36cf38b85af677262",
    "actions/setup-python": "a26af69be951a213d495a4c3e4e4022e16d87065"
  }
}
```

Run the scanner with `--lockfile`:

```bash
workflow-sentinel .github/workflows --lockfile action-lockfile.json
```

When enabled, WS007 is emitted if an external reference is absent from the lockfile or does not exactly match its approved SHA. Local actions (for example `./.github/actions/test`) are not checked. The lockfile validates references; it does not resolve tags or fetch upstream repositories. Obtain and review SHAs from trusted upstream release information before updating the lock.


## Generate a lockfile template

The helper script extracts only references that are already pinned to full commit SHAs:

```bash
python scripts/generate_action_lockfile.py .github/workflows --output action-lockfile.json
```

Mutable tags and branches are deliberately skipped. Conflicting SHAs for the same dependency fail closed. Review the generated entries against trusted upstream sources before committing the lockfile; this helper does not resolve or verify remote tags.


## Dependency path identity

Lockfile keys preserve the exact path spelling found in the uses reference. Owner, repository, and nested path casing are not silently rewritten: the scanner compares the key to the workflow reference as written. Keys must contain at least an owner and repository segment, may not contain whitespace, backslashes, empty segments, dot or dot-dot traversal segments, or an embedded at-sign ref separator. The generator and validator use the same path validation. SHA values are compared case-insensitively, but dependency path identity is preserved.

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

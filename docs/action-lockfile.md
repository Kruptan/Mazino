# Action SHA lockfile

Create a JSON lockfile that maps each external action or reusable workflow path to its reviewed full commit SHA:

```json
{
  "version": 1,
  "actions": {
    "actions/checkout": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "actions/setup-python": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
  }
}
```

Run the scanner with `--lockfile`:

```bash
workflow-sentinel .github/workflows --lockfile action-lockfile.json
```

When enabled, WS007 is emitted if an external reference is absent from the lockfile or does not exactly match its approved SHA. Local actions (for example `./.github/actions/test`) are not checked. The lockfile validates references; it does not resolve tags or fetch upstream repositories. Obtain and review SHAs from trusted upstream release information before updating the lock.

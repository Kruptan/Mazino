# Mutation testing

The mutation profile checks whether regression tests detect deliberate weakening of the high-impact rule logic. It is bounded to `src/workflow_sentinel/rules.py` and the focused permission, untrusted-context, checkout, and lockfile test modules.

## Run locally

Install the optional profile and execute it on a supported Unix-like environment:

```bash
python -m pip install -e ".[dev,mutation]"
mutmut run --exit-code
mutmut results
```

Mutmut stores its working state in `.mutmut-cache/`. The repository ignores this generated directory; do not commit its contents.

## Automated schedule

The **Mutation testing** workflow runs weekly and can also be started manually from the Actions tab. It uses a pinned mutmut version and retains the summary plus cache as a 14-day workflow artifact, including when the job fails.

## Interpreting results

- **Killed** mutants indicate that at least one selected test detected the changed behavior.
- **Survived** mutants identify behavior changes not detected by the selected tests and should be reviewed.
- **Timeouts** and **errors** are not evidence that a mutant was killed; inspect the retained output.

Mutation results are a test-quality signal, not a security certification. Review surviving mutants for relevance before changing production behavior or adding assertions.

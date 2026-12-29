# Suppression policy

Suppressions are intended for documented, temporary exceptions—not as a substitute for fixing a workflow risk.

## Directive format

A directive has this form:

```yaml
# workflow-sentinel: ignore WS003 reason="Pinned by an internal release process" expires=2099-01-01
```

The rule identifier must use the `WS` plus three-digit format, the reason must be non-empty, and the expiry must be a valid ISO date (`YYYY-MM-DD`).

## Review expectations

1. Explain why the finding is not actionable in this workflow.
2. Set an expiry date and choose the shortest practical exception period.
3. Keep the directive adjacent to the affected workflow setting.
4. Revisit the exception before expiry and remove it when no longer needed.
5. Include suppression changes in normal code review.

Malformed, expired, or unmatched directives produce `WS008` diagnostics. A directive that does not suppress a matching finding should be treated as stale and investigated.

Do not use suppressions to hide critical findings without a documented risk decision from the repository's maintainers.

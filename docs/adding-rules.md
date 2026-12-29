# Adding a detection rule

1. Describe the threat condition and the exact YAML structure required to trigger it.
2. Add the rule implementation in rules.py and assign the next stable WS identifier.
3. Add a positive fixture for the risky shape and negative fixtures for close safe variants.
4. Keep malformed mappings and unsupported expressions from crashing the analyzer.
5. Add the rule to RULE_CATALOG with a concise description and actionable remediation.
6. Update the rule catalog, security model, and coverage matrix.
7. Add serialization assertions if the finding changes severity, location, or metadata.

A rule should report a statically supported pattern, not infer exploitability from a partial workflow. Explain assumptions and limitations in the finding message or security documentation.

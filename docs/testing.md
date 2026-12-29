# Testing workflow-sentinel

Install the development dependencies and run the default suite:

```bash
python -m pip install -e '.[dev]'
pytest
```

The default suite includes deterministic Hypothesis property checks. These are bounded for predictable pull-request CI time. Run the property module directly when iterating on rule invariants:

```bash
pytest tests/test_rules_properties.py -q
```

Run focused regression tests by naming the relevant module, for example:

```bash
pytest tests/test_scanner_yaml_edges.py tests/test_local_reusable_workflows.py -q
```

Mutation testing is a planned extended quality gate, not currently part of the installed test command. It should be introduced with a pinned tool, selected security-rule targets, a reproducible configuration, and a scheduled or manually triggered CI job so ordinary pull requests remain fast. Do not interpret the current property suite as mutation-test coverage.


## Parser property tests

The scanner property suite also generates bounded YAML-shaped mappings and malformed text. It checks that accepted mappings produce deterministic finding lists, invalid documents fail with the documented ValueError boundary, and source coordinates remain within the generated input. The examples are derandomized and capped to keep pull-request CI predictable.

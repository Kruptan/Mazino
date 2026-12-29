# Maintainer release checklist

Use this checklist when preparing a tagged release.

## Before release

- [ ] Review the open roadmap issues and identify any release-blocking security gaps.
- [ ] Run the full test suite and the configured lint/type checks.
- [ ] Confirm the package can be built and installed from the generated distribution artifacts.
- [ ] Exercise the CLI entry point against representative valid and invalid workflow inputs.
- [ ] Validate JSON and SARIF output with independent consumers where practical.
- [ ] Review dependency updates and action references for immutable pins.
- [ ] Confirm the README, rule catalog, configuration docs, and changelog describe the shipped behavior.

## Release

- [ ] Create the release from the intended commit or protected tag.
- [ ] Verify the published package and container identify the same source revision.
- [ ] Retain build and provenance artifacts according to the project's release policy.

## After release

- [ ] Smoke-test installation and the documented quick-start command.
- [ ] Confirm the release page links to the correct source revision and changelog.
- [ ] Record known limitations and follow-up issues.
- [ ] Update the roadmap with completed work and remaining blockers.

A checklist item is evidence to collect, not an automatic approval. Do not publish if a required validation is failing or its result is unknown.

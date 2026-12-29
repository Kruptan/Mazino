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


## Workflow evidence map

| Evidence | Repository workflow | Maintainer action |
| --- | --- | --- |
| Supported-Python test matrix | .github/workflows/ci.yml | Confirm every matrix job passes. |
| Lint and formatting | .github/workflows/lint.yml and .github/workflows/pre-commit.yml | Confirm both jobs pass on the release candidate. |
| Static security analysis | .github/workflows/codeql.yml and .github/workflows/security-scan.yml | Review alerts and scanner output; do not treat a clean run as proof of security. |
| SBOM generation | .github/workflows/sbom.yml | Download and inspect the generated SBOM artifact. |
| Package build/install | .github/workflows/package-smoke.yml | Confirm installation and CLI smoke tests pass. |
| Container build | .github/workflows/container.yml | Confirm the image builds from the intended source revision. |
| Release publication | .github/workflows/release.yml | Verify the published package version and source tag. |
| Container publication | .github/workflows/publish-container.yml | Verify image tags and source revision. |

## Manual release gates

- Verify that the release tag points to the reviewed commit and is protected according to repository policy.
- Review all dependency and workflow-action changes; do not merge unresolved dependency updates into a release candidate.
- Verify the SBOM artifact is attached to the intended run and corresponds to the release commit.
- Verify provenance or artifact attestations only if the relevant workflow is explicitly configured and the verification command succeeds. Artifact attestations are not assumed to exist merely because a release workflow completed.
- Record the workflow run URLs and any manual verification results with the release notes.

If a workflow is absent, disabled, skipped, or has no artifact, record that evidence as unavailable and keep the corresponding manual gate open.

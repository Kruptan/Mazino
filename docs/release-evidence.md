# Release evidence and verification

A successful release is a set of independently reviewable artifacts and workflow results, not a single green check.

## Required evidence

- Commit and tag identity: verify the tag resolves to the exact reviewed commit.
- Test matrix: all supported Python versions complete successfully.
- Static checks: lint, pre-commit, CodeQL, and repository security scan results are reviewed.
- Package: the distribution builds, installs, and exposes the documented CLI entry point.
- SBOM: the SBOM artifact is present, downloadable, and tied to the release workflow run.
- Container: the built image and published tag identify the expected source revision.

## Provenance boundary

Do not claim that package or container provenance is cryptographically verified unless an attestation is actually generated and the verification command succeeds against the repository identity and release digest. A build log, a tag, or an SBOM is not a substitute for an artifact attestation.

## Recording evidence

Record the release commit, tag, workflow run URLs, package version, container digest, SBOM artifact name, and any manual checks. Keep unavailable evidence explicitly marked as unavailable rather than inferring success.

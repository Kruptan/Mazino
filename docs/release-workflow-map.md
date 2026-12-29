# Release workflow map

| Workflow file | Role |
| --- | --- |
| .github/workflows/ci.yml | Python test matrix |
| .github/workflows/lint.yml | Ruff and lint checks |
| .github/workflows/pre-commit.yml | Pre-commit validation |
| .github/workflows/codeql.yml | CodeQL analysis |
| .github/workflows/security-scan.yml | Workflow-sentinel security scan |
| .github/workflows/sbom.yml | SBOM generation |
| .github/workflows/package-smoke.yml | Build/install smoke test |
| .github/workflows/container.yml | Container build validation |
| .github/workflows/release.yml | Package release |
| .github/workflows/publish-container.yml | Container publication |

The file names above identify configured workflow definitions. Their presence does not prove that a particular run executed or that an artifact was retained; inspect the release commit's actual workflow runs and artifacts.

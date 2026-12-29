# Reusable workflow references

Pin remote reusable workflow references to a full 40-character commit SHA:

```yaml
jobs:
  deploy:
    uses: acme/platform/.github/workflows/deploy.yml@0123456789abcdef0123456789abcdef01234567
    permissions:
      contents: read
```

A branch or tag such as `@main` can move and is reported by WS003. The scanner
checks the reference format; it does not resolve a tag to verify its current SHA.
The called workflow's token permissions are constrained by the caller. Grant
only the scopes needed and review the called workflow before trusting it.

"""Verify that the published release tag matches the package version."""
import os
from pathlib import Path
import tomllib

tag = os.environ.get("RELEASE_TAG", "")
project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))["project"]
expected = "v" + project["version"]
if tag != expected:
    raise SystemExit(f"Release tag {tag!r} does not match package version {expected!r}")
print(f"Verified release tag {tag}")

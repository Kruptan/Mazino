"""Security rules for GitHub Actions workflow documents."""
from dataclasses import asdict, dataclass
from typing import Any, Optional
import re

UNTRUSTED_CONTEXT = re.compile(
    r"\$\{\{\s*github\.(?:"
    r"event\.(?:issue|pull_request|comment|review|discussion)\."
    r"(?:title|body|head\.ref|head\.label|comment\.body)|"
    r"event\.head_commit\.message|head_ref|ref|ref_name"
    r")\s*\}\}",
    re.IGNORECASE,
)
SHA = re.compile(r"^[0-9a-f]{40}$", re.IGNORECASE)

@dataclass(frozen=True)
class Finding:
    rule_id: str
    severity: str
    message: str
    file: str
    location: str
    start_line: Optional[int] = None
    start_column: Optional[int] = None
    end_line: Optional[int] = None
    end_column: Optional[int] = None
    def to_dict(self) -> dict[str, str]:
        return asdict(self)

def _mapping(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}

def _add(out, rule, severity, message, filename, location):
    out.append(Finding(rule, severity, message, filename, location))

def analyze_workflow(workflow: dict[str, Any], filename: str, action_lock: Optional[dict[str, str]] = None) -> list[Finding]:
    findings: list[Finding] = []
    def check_lock(uses: Any, location: str) -> None:
        if action_lock is None or not isinstance(uses, str) or uses.startswith("./") or "@" not in uses:
            return
        name, ref = uses.rsplit("@", 1)
        expected = action_lock.get(name)
        if expected is None:
            _add(findings, "WS007", "high", f"Action or reusable workflow '{name}' is missing from the action lockfile.", filename, location)
        elif ref.lower() != expected.lower():
            _add(findings, "WS007", "high", f"Reference for '{name}' does not match the SHA recorded in the action lockfile.", filename, location)
    jobs = _mapping(workflow.get("jobs"))
    permissions = workflow.get("permissions")
    if permissions is None and not any(_mapping(job).get("permissions") is not None for job in jobs.values()):
        _add(findings, "WS001", "warning", "No explicit permissions are set; define least-privilege token scopes.", filename, "permissions")
    if isinstance(permissions, str) and permissions.lower() == "write-all":
        _add(findings, "WS002", "high", "Workflow grants write-all permissions; use explicit least-privilege scopes.", filename, "permissions")
    elif isinstance(permissions, dict) and any(str(v).lower() == "write" for v in permissions.values()):
        _add(findings, "WS002", "warning", "Workflow-level write permissions are enabled; verify each scope is required.", filename, "permissions")
    trigger = workflow.get("on", workflow.get(True, {}))
    trigger_map = _mapping(trigger)
    pr_target = "pull_request_target" in trigger_map or trigger == "pull_request_target"
    for job_name, raw_job in jobs.items():
        job = _mapping(raw_job)
        job_path = f"jobs.{job_name}"
        job_permissions = job.get("permissions")
        if job_permissions == "write-all":
            _add(findings, "WS002", "high", "Job grants write-all permissions; use explicit least-privilege scopes.", filename, f"{job_path}.permissions")
        elif isinstance(job_permissions, dict) and any(str(value).lower() == "write" for value in job_permissions.values()):
            _add(findings, "WS002", "warning", "Job-level write permissions are enabled; verify each scope is required.", filename, f"{job_path}.permissions")
        reusable_uses = job.get("uses")
        check_lock(reusable_uses, f"{job_path}.uses")
        if isinstance(reusable_uses, str) and "@" in reusable_uses:
            ref = reusable_uses.rsplit("@", 1)[-1]
            if not SHA.fullmatch(ref):
                _add(findings, "WS003", "warning", f"Reusable workflow '{reusable_uses}' is not pinned to a full commit SHA.", filename, f"{job_path}.uses")
        steps = job.get("steps", [])
        if not isinstance(steps, list):
            continue
        checkout_untrusted_ref = False
        for index, raw_step in enumerate(steps):
            step = _mapping(raw_step)
            loc = f"{job_path}.steps[{index}]"
            uses = step.get("uses")
            if isinstance(uses, str):
                check_lock(uses, f"{loc}.uses")
                ref = uses.rsplit("@", 1)[-1]
                if "@" in uses and not SHA.fullmatch(ref) and not ref.startswith("./"):
                    _add(findings, "WS003", "warning", f"Action '{uses}' is not pinned to a full commit SHA.", filename, f"{loc}.uses")
                if uses.lower().startswith("actions/checkout@"):
                    with_args = _mapping(step.get("with"))
                    if str(with_args.get("persist-credentials", True)).lower() != "false":
                        _add(findings, "WS005", "warning", "Checkout persists the repository token; set persist-credentials: false when possible.", filename, f"{loc}.with.persist-credentials")
                    ref_value = str(with_args.get("ref", ""))
                    if (ref_value.startswith("refs/pull/")
                            or re.search(r"\$\{\{\s*github\.event\.pull_request\.head\.(?:sha|ref)\s*\}\}", ref_value, re.IGNORECASE)):
                        checkout_untrusted_ref = True
            run = step.get("run")
            if isinstance(run, str) and UNTRUSTED_CONTEXT.search(run):
                _add(findings, "WS004", "high", "Untrusted GitHub event data is interpolated directly into a shell script.", filename, f"{loc}.run")
        if pr_target and checkout_untrusted_ref:
            _add(findings, "WS006", "critical", "pull_request_target workflow checks out a pull-request ref; untrusted code may run with a privileged token.", filename, job_path)
    return findings

RULE_CATALOG = [
    {"id": "WS001", "severity": "warning", "title": "Missing explicit permissions", "description": "No explicit token permissions are set.", "remediation": "Declare the minimum required GITHUB_TOKEN permissions."},
    {"id": "WS002", "severity": "warning", "title": "Broad write permissions", "description": "Workflow or job permissions include broad write access.", "remediation": "Replace broad grants with narrowly scoped permissions."},
    {"id": "WS003", "severity": "warning", "title": "Mutable action reference", "description": "An action or reusable workflow is not pinned to a full commit SHA.", "remediation": "Pin the dependency to a reviewed 40-character commit SHA."},
    {"id": "WS004", "severity": "high", "title": "Untrusted shell interpolation", "description": "Untrusted GitHub event data is interpolated directly into a shell script.", "remediation": "Pass untrusted values through environment variables and validate them."},
    {"id": "WS005", "severity": "warning", "title": "Checkout credential persistence", "description": "Checkout persists repository credentials.", "remediation": "Set persist-credentials to false when Git authentication is not required."},
    {"id": "WS006", "severity": "critical", "title": "Privileged pull request checkout", "description": "A pull_request_target workflow checks out an untrusted pull request ref.", "remediation": "Do not execute untrusted pull request code in a privileged workflow."},
    {"id": "WS007", "severity": "high", "title": "Action lockfile mismatch", "description": "An external action or reusable workflow is missing from or mismatched with the SHA lockfile.", "remediation": "Add the exact dependency path and reviewed commit SHA to the lockfile."},,
    {"id": "WS008", "severity": "warning", "title": "Invalid or expired suppression", "description": "An inline suppression is malformed, expired, or does not match a finding.", "remediation": "Use a valid rule ID, non-empty reason, and future ISO expiry date, or remove the directive."},
    {"id": "WS009", "severity": "high", "title": "Unresolved local reusable workflow", "description": "A local reusable workflow reference is missing or escapes the repository root.", "remediation": "Correct the relative path and keep the referenced workflow inside the repository."},
]

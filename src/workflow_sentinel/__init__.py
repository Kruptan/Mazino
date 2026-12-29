"""Public Python API for workflow-sentinel."""

from .rules import Finding, analyze_workflow
from .scanner import scan

__version__ = "0.1.0"

__all__ = ["__version__", "Finding", "analyze_workflow", "scan"]

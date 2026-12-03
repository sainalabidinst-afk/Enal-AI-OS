"""
Architecture Base Types
=======================

Shared types for architecture pattern analysis to avoid circular imports.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class ArchitectureSeverity:
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


@dataclass
class ArchitectureFinding:
    """A single architecture pattern finding."""

    category: str
    severity: str
    description: str
    recommendation: str
    line_number: int
    confidence: float = 1.0
    pattern: str = ""
    examples: list[str] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "category": self.category,
            "severity": self.severity,
            "description": self.description,
            "recommendation": self.recommendation,
            "line_number": self.line_number,
            "confidence": round(self.confidence, 2),
            "pattern": self.pattern,
            "examples": self.examples,
        }
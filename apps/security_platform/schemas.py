"""
Unified schemas for Security Platform
=====================================

Unified Pydantic v2 models for the Security Platform consolidating:
- Security Engineer: Threat modeling, vulnerability assessment
- Cybersecurity Analyst: SOC operations, incident response
- Reverse Engineer: REA Morluto engine for binary analysis
- DevSecOps: CI/CD security gates, dependency scanning
- Compliance: Regulatory compliance, audit automation
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class SecurityTargetType(StrEnum):
    """Types of security targets."""

    NATIVE_BINARY = "native_binary"
    ELECTRON_JS = "electron_js"
    DOTNET_ASSEMBLY = "dotnet_assembly"
    WEB_APPLICATION = "web_application"
    CONTAINER_IMAGE = "container_image"
    SOURCE_CODE = "source_code"


class VulnerabilitySeverity(StrEnum):
    """Vulnerability severity levels."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class ThreatModelRequest(BaseModel):
    """Request for threat modeling analysis."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    target_path: str = Field(..., description="Path to target system/application")
    target_type: SecurityTargetType = Field(default=SecurityTargetType.SOURCE_CODE)
    scope: list[str] = Field(default_factory=list, description="Specific components to analyze")
    include_third_party: bool = True
    compliance_frameworks: list[str] = Field(default_factory=list)


class VulnerabilityFinding(BaseModel):
    """Individual vulnerability finding."""

    vulnerability_id: str = Field(default_factory=lambda: f"VULN-{uuid4().hex[:8]}")
    severity: VulnerabilitySeverity
    title: str
    description: str
    file_path: str | None = None
    line_number: int | None = None
    cve_id: str | None = None
    cwe_id: str | None = None
    cvss_score: float | None = None
    evidence: dict[str, Any] = Field(default_factory=dict)
    remediation: str | None = None


class ThreatModelResult(BaseModel):
    """Result of threat modeling analysis."""

    model_id: str = Field(default_factory=lambda: f"TM-{uuid4().hex[:8]}")
    target_path: str
    target_type: SecurityTargetType
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    vulnerabilities: list[VulnerabilityFinding] = Field(default_factory=list)
    attack_vectors: list[str] = Field(default_factory=list)
    risk_score: float = Field(ge=0.0, le=10.0, default=0.0)
    recommendations: list[str] = Field(default_factory=list)


class ReverseEngineerRequest(BaseModel):
    """Request for binary reverse engineering."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    binary_path: str = Field(..., description="Path to binary file")
    analysis_depth: str = Field(default="standard", pattern="^(basic|standard|deep)$")
    extract_strings: bool = True
    extract_functions: bool = True
    extract_imports: bool = True
    extract_cfg: bool = True


class REAEvidence(BaseModel):
    """Atomic evidence entry from REA analysis."""

    evidence_id: str = Field(default_factory=lambda: f"EVID-{uuid4().hex[:8]}")
    target_type: str
    target_path: str
    summary: str
    observations: list[str] = Field(default_factory=list)
    inferences: list[str] = Field(default_factory=list)
    unknowns: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class REAAnalysisResult(BaseModel):
    """Complete reverse-engineering analysis result."""

    analysis_id: str = Field(default_factory=lambda: f"ANA-{uuid4().hex[:8]}")
    target_path: str
    target_type: str
    summary: str
    evidence: list[REAEvidence] = Field(default_factory=list)
    artifacts: list[dict[str, Any]] = Field(default_factory=list)
    findings: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class DevSecOpsScanRequest(BaseModel):
    """Request for DevSecOps pipeline scan."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    repository_url: str
    branch: str = "main"
    scan_types: list[str] = Field(default_factory=lambda: ["sast", "dast", "sca", "secrets", "iac"])
    fail_on_severity: str = "high"
    fail_on_cvss: float | None = None


class PipelineScanResult(BaseModel):
    """Result of DevSecOps pipeline scan."""

    scan_id: str = Field(default_factory=lambda: f"SCAN-{uuid4().hex[:8]}")
    repository_url: str
    branch: str
    started_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    completed_at: datetime | None = None
    status: str = "pending"
    findings: dict[str, list[VulnerabilityFinding]] = Field(default_factory=dict)
    summary: dict[str, int] = Field(default_factory=dict)
    passed: bool = False


class ComplianceFramework(StrEnum):
    """Supported compliance frameworks."""

    SOC2 = "soc2"
    ISO27001 = "iso27001"
    GDPR = "gdpr"
    HIPAA = "hipaa"
    PCI_DSS = "pci_dss"
    NIST_800_53 = "nist_800_53"


class ComplianceCheckRequest(BaseModel):
    """Request for compliance audit."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    frameworks: list[ComplianceFramework]
    scope: list[str] = Field(default_factory=list)
    evidence_paths: list[str] = Field(default_factory=list)


class ComplianceResult(BaseModel):
    """Result of compliance audit."""

    audit_id: str = Field(default_factory=lambda: f"AUD-{uuid4().hex[:8]}")
    frameworks: list[ComplianceFramework]
    started_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    completed_at: datetime | None = None
    status: str = "in_progress"
    controls_tested: int = 0
    controls_passed: int = 0
    controls_failed: int = 0
    findings: list[dict[str, Any]] = Field(default_factory=list)
    evidence_collected: list[str] = Field(default_factory=list)

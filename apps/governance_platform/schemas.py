"""
Unified schemas for Governance Platform
========================================

Unified Pydantic v2 models for the Governance Platform consolidating:
- Legal Advisor: Contract analysis, regulatory interpretation
- Compliance: Regulatory compliance, audit automation (from security_platform)
- AI Ethics: Fairness auditing, bias detection, explainability (from security_platform)
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ContractType(StrEnum):
    """Types of legal contracts."""

    NDA = "nda"
    MSA = "msa"  # Master Services Agreement
    SLA = "sla"  # Service Level Agreement
    DPA = "dpa"  # Data Processing Agreement
    EMPLOYMENT = "employment"
    VENDOR = "vendor"
    PARTNERSHIP = "partnership"
    LICENSE = "license"
    NDA_MUTUAL = "nda_mutual"


class ContractAnalysisRequest(BaseModel):
    """Request for contract analysis."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    contract_text: str
    contract_type: ContractType
    jurisdiction: str | None = None
    party_role: str = "first_party"  # first_party, second_party
    focus_areas: list[str] = Field(default_factory=list)


class ContractAnalysisResult(BaseModel):
    """Result of contract analysis."""

    analysis_id: str = Field(default_factory=lambda: f"CA-{uuid4().hex[:8]}")
    contract_type: ContractType
    risk_score: float = Field(ge=0.0, le=1.0, default=0.0)
    key_clauses: list[dict[str, Any]] = Field(default_factory=list)
    risks: list[dict[str, Any]] = Field(default_factory=list)
    obligations: list[dict[str, Any]] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    missing_clauses: list[str] = Field(default_factory=list)
    analyzed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class RegulationType(StrEnum):
    """Types of regulations."""

    GDPR = "gdpr"
    CCPA = "ccpa"
    HIPAA = "hipaa"
    SOX = "sox"
    PCI_DSS = "pci_dss"
    ISO_27001 = "iso_27001"
    NIST_CSF = "nist_csf"
    SOC2 = "soc2"
    AI_ACT = "eu_ai_act"


class RegulatoryComplianceRequest(BaseModel):
    """Request for regulatory compliance check."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    organization_type: str
    jurisdiction: str
    regulations: list[RegulationType]
    current_controls: list[str] = Field(default_factory=list)
    data_types: list[str] = Field(default_factory=list)
    processing_activities: list[str] = Field(default_factory=list)


class ComplianceAssessmentResult(BaseModel):
    """Result of regulatory compliance assessment."""

    assessment_id: str = Field(default_factory=lambda: f"COMP-{uuid4().hex[:8]}")
    jurisdiction: str
    regulations: list[RegulationType]
    overall_compliance_score: float = Field(ge=0.0, le=1.0, default=0.0)
    gaps: list[dict[str, Any]] = Field(default_factory=list)
    required_actions: list[dict[str, Any]] = Field(default_factory=list)
    priority_actions: list[str] = Field(default_factory=list)
    estimated_effort_hours: int = 0
    assessed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class AIModelType(StrEnum):
    """Types of AI models for ethics assessment."""

    LLM = "llm"
    CLASSIFICATION = "classification"
    REGRESSION = "regression"
    RECOMMENDATION = "recommendation"
    COMPUTER_VISION = "computer_vision"
    NLP = "nlp"
    GENERATIVE = "generative"
    RL = "reinforcement_learning"


class EthicsAssessmentRequest(BaseModel):
    """Request for AI ethics assessment."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    model_name: str
    model_type: AIModelType
    use_case: str
    training_data_description: str
    intended_users: list[str]
    deployment_context: str
    protected_attributes: list[str] = Field(default_factory=list)


class EthicsAssessmentResult(BaseModel):
    """Result of AI ethics assessment."""

    assessment_id: str = Field(default_factory=lambda: f"ETH-{uuid4().hex[:8]}")
    model_name: str
    model_type: AIModelType
    overall_risk_level: str = Field(pattern="^(low|medium|high|critical)$")
    fairness_score: float = Field(ge=0.0, le=1.0, default=0.0)
    transparency_score: float = Field(ge=0.0, le=1.0, default=0.0)
    accountability_score: float = Field(ge=0.0, le=1.0, default=0.0)
    privacy_score: float = Field(ge=0.0, le=1.0, default=0.0)
    safety_score: float = Field(ge=0.0, le=1.0, default=0.0)
    identified_risks: list[dict[str, Any]] = Field(default_factory=list)
    mitigation_strategies: list[str] = Field(default_factory=list)
    compliance_notes: list[str] = Field(default_factory=list)
    assessed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

"""
Unified schemas for Infrastructure Platform
============================================

Unified Pydantic v2 models for the Infrastructure Platform consolidating:
- DevOps Assistant: CI/CD pipelines, deployment automation
- SRE Engineer: SLO/SLI tracking, incident response, chaos engineering
- Cloud Architect: Landing zones, multi-cloud strategy, cost optimization
- Infrastructure Engineer: Terraform, Ansible, Kubernetes, networking
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class CloudProvider(StrEnum):
    """Supported cloud providers."""

    AWS = "aws"
    AZURE = "azure"
    GCP = "gcp"
    ON_PREMISE = "on_premise"
    MULTI_CLOUD = "multi_cloud"


class InfrastructureTargetType(StrEnum):
    """Types of infrastructure targets."""

    KUBERNETES_CLUSTER = "kubernetes_cluster"
    VM_INSTANCE = "vm_instance"
    SERVERLESS_FUNCTION = "serverless_function"
    DATABASE_INSTANCE = "database_instance"
    NETWORK_INFRASTRUCTURE = "network_infrastructure"
    STORAGE_BUCKET = "storage_bucket"
    LOAD_BALANCER = "load_balancer"


class IaCTool(StrEnum):
    """Supported Infrastructure as Code tools."""

    TERRAFORM = "terraform"
    ANSIBLE = "ansible"
    PULUMI = "pulumi"
    CROSSPLANE = "crossplane"
    CLOUDFORMATION = "cloudformation"
    ARM_TEMPLATE = "arm_template"
    BICEP = "bicep"


class DeploymentStrategy(StrEnum):
    """Deployment strategies."""

    BLUE_GREEN = "blue_green"
    CANARY = "canary"
    ROLLING = "rolling"
    RECREATE = "recreate"


class PipelineRequest(BaseModel):
    """Request for CI/CD pipeline generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    repository_url: str
    branch: str = "main"
    language: str = "python"
    framework: str | None = None
    cloud_provider: CloudProvider = CloudProvider.AWS
    iac_tool: IaCTool = IaCTool.TERRAFORM
    deployment_strategy: DeploymentStrategy = DeploymentStrategy.ROLLING
    environments: list[str] = Field(default_factory=lambda: ["dev", "staging", "prod"])
    approval_required: bool = True


class PipelineResult(BaseModel):
    """Result of pipeline generation."""

    pipeline_id: str = Field(default_factory=lambda: f"PIPE-{uuid4().hex[:8]}")
    repository_url: str
    branch: str
    generated_files: list[str] = Field(default_factory=list)
    estimated_duration_minutes: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class SLODefinition(BaseModel):
    """Service Level Objective definition."""

    name: str
    description: str
    sli_query: str
    target: float = Field(ge=0.0, le=1.0)
    window_days: int = 30
    alert_threshold: float = 0.95


class SLOReport(BaseModel):
    """SLO compliance report."""

    report_id: str = Field(default_factory=lambda: f"SLO-{uuid4().hex[:8]}")
    slo_name: str
    period_start: datetime
    period_end: datetime
    actual_value: float = Field(ge=0.0, le=1.0)
    target_value: float = Field(ge=0.0, le=1.0)
    error_budget_remaining: float = Field(ge=0.0, le=1.0)
    status: str = "meeting"  # meeting, at_risk, breached
    burn_rate: float = 1.0


class LandingZoneRequest(BaseModel):
    """Request for cloud landing zone design."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    cloud_provider: CloudProvider
    organization_name: str
    environments: list[str] = Field(default_factory=lambda: ["dev", "staging", "prod"])
    compliance_frameworks: list[str] = Field(default_factory=list)
    networking_requirements: dict[str, Any] = Field(default_factory=dict)
    security_baseline: str = "cis_benchmark"


class LandingZoneResult(BaseModel):
    """Result of landing zone design."""

    design_id: str = Field(default_factory=lambda: f"LZ-{uuid4().hex[:8]}")
    cloud_provider: CloudProvider
    organization_name: str
    account_structure: dict[str, Any] = Field(default_factory=dict)
    networking_topology: dict[str, Any] = Field(default_factory=dict)
    security_controls: list[str] = Field(default_factory=list)
    estimated_monthly_cost_usd: float = 0.0
    generated_files: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class IncidentResponseRequest(BaseModel):
    """Request for incident response runbook generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    incident_type: str
    severity: str = Field(pattern="^(critical|high|medium|low)$")
    affected_services: list[str] = Field(default_factory=list)
    runbook_template: str | None = None


class IncidentRunbook(BaseModel):
    """Generated incident response runbook."""

    runbook_id: str = Field(default_factory=lambda: f"IR-{uuid4().hex[:8]}")
    incident_type: str
    severity: str
    steps: list[dict[str, Any]] = Field(default_factory=list)
    escalation_contacts: list[dict[str, str]] = Field(default_factory=list)
    communication_plan: dict[str, str] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

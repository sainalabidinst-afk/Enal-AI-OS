"""
Unified schemas for Business Platform
=====================================

Unified Pydantic v2 models for the Business Platform consolidating:
- Business Analyst: Process modeling, requirements engineering
- Finance Analyst: Financial modeling, risk analysis, forecasting
- Supply Chain Analyst: Logistics optimization, demand forecasting
- Product Manager: Roadmap management, backlog prioritization
- Innovation Strategist: Trend analysis, R&D portfolio management
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ProcessModelType(StrEnum):
    """Types of process models."""

    BPMN = "bpmn"
    UML_ACTIVITY = "uml_activity"
    FLOWCHART = "flowchart"
    VALUE_STREAM = "value_stream"
    SIPOC = "sipoc"


class ProcessModelRequest(BaseModel):
    """Request for business process modeling."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    description: str = ""
    model_type: ProcessModelType = ProcessModelType.BPMN
    scope: str = ""
    stakeholders: list[str] = Field(default_factory=list)
    current_state: dict[str, Any] | None = None
    desired_state: dict[str, Any] | None = None


class ProcessModelResult(BaseModel):
    """Result of process modeling."""

    model_id: str = Field(default_factory=lambda: f"PM-{uuid4().hex[:8]}")
    name: str
    model_type: ProcessModelType
    diagram: dict[str, Any] = Field(default_factory=dict)
    steps: list[dict[str, Any]] = Field(default_factory=list)
    participants: list[str] = Field(default_factory=list)
    artifacts: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class FinancialModelRequest(BaseModel):
    """Request for financial modeling."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    model_type: str = Field(pattern="^(dcf|comps|precedent|merger|lbo|budget|forecast)$")
    company_data: dict[str, Any]
    assumptions: dict[str, Any] = Field(default_factory=dict)
    projection_years: int = Field(default=5, ge=1, le=10)
    discount_rate: float | None = None
    terminal_growth_rate: float | None = None


class FinancialModelResult(BaseModel):
    """Result of financial modeling."""

    model_id: str = Field(default_factory=lambda: f"FM-{uuid4().hex[:8]}")
    model_type: str
    valuation: dict[str, float] = Field(default_factory=dict)
    key_metrics: dict[str, float] = Field(default_factory=dict)
    sensitivity_analysis: dict[str, Any] = Field(default_factory=dict)
    charts: list[dict[str, Any]] = Field(default_factory=list)
    assumptions: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class RiskAnalysisRequest(BaseModel):
    """Request for risk analysis."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    portfolio: dict[str, float]
    risk_factors: list[str] = Field(default_factory=list)
    confidence_level: float = Field(default=0.95, ge=0.9, le=0.99)
    time_horizon_days: int = 252
    method: str = "historical"  # historical, parametric, monte_carlo


class RiskAnalysisResult(BaseModel):
    """Result of risk analysis."""

    analysis_id: str = Field(default_factory=lambda: f"RISK-{uuid4().hex[:8]}")
    var_95: float
    var_99: float
    expected_shortfall: float
    max_drawdown: float
    volatility: float
    sharpe_ratio: float
    correlations: dict[str, dict[str, float]] = Field(default_factory=dict)
    stress_test_results: dict[str, float] = Field(default_factory=dict)
    calculated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class DemandForecastRequest(BaseModel):
    """Request for demand forecasting."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    historical_data: list[dict[str, Any]]
    product_id: str | None = None
    location: str | None = None
    horizon_days: int = Field(default=90, ge=1, le=365)
    frequency: str = "D"  # D=daily, W=weekly, M=monthly
    seasonality: bool = True
    holidays: list[str] | None = None


class DemandForecastResult(BaseModel):
    """Result of demand forecasting."""

    forecast_id: str = Field(default_factory=lambda: f"FC-{uuid4().hex[:8]}")
    product_id: str | None = None
    location: str | None = None
    forecast: list[dict[str, Any]] = Field(default_factory=list)
    accuracy_metrics: dict[str, float] = Field(default_factory=dict)
    model_used: str = ""
    generated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class LogisticsOptimizationRequest(BaseModel):
    """Request for logistics optimization."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    warehouses: list[dict[str, Any]]
    customers: list[dict[str, Any]]
    vehicles: list[dict[str, Any]]
    constraints: dict[str, Any] = Field(default_factory=dict)
    objective: str = "minimize_cost"  # minimize_cost, minimize_time, maximize_utilization


class LogisticsOptimizationResult(BaseModel):
    """Result of logistics optimization."""

    optimization_id: str = Field(default_factory=lambda: f"LOG-{uuid4().hex[:8]}")
    routes: list[dict[str, Any]] = Field(default_factory=list)
    total_cost: float = 0.0
    total_distance_km: float = 0.0
    total_time_hours: float = 0.0
    vehicle_utilization: dict[str, float] = Field(default_factory=dict)
    unserved_customers: list[str] = Field(default_factory=list)
    solved_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class RoadmapRequest(BaseModel):
    """Request for product roadmap generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    product_name: str
    vision: str
    time_horizon_months: int = Field(default=12, ge=3, le=36)
    themes: list[dict[str, Any]] = Field(default_factory=list)
    capacity: dict[str, int] = Field(default_factory=dict)
    constraints: list[str] = Field(default_factory=list)


class RoadmapResult(BaseModel):
    """Result of roadmap generation."""

    roadmap_id: str = Field(default_factory=lambda: f"RM-{uuid4().hex[:8]}")
    product_name: str
    timeline: list[dict[str, Any]] = Field(default_factory=list)
    total_effort: dict[str, int] = Field(default_factory=dict)
    milestones: list[dict[str, Any]] = Field(default_factory=list)
    dependencies: list[dict[str, Any]] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class InnovationScanRequest(BaseModel):
    """Request for innovation trend scanning."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    industry: str
    technologies: list[str] = Field(default_factory=list)
    time_horizon_years: int = Field(default=3, ge=1, le=10)
    regions: list[str] = Field(default_factory=lambda: ["global"])
    competitors: list[str] = Field(default_factory=list)


class InnovationScanResult(BaseModel):
    """Result of innovation trend scanning."""

    scan_id: str = Field(default_factory=lambda: f"INN-{uuid4().hex[:8]}")
    industry: str
    trends: list[dict[str, Any]] = Field(default_factory=list)
    emerging_technologies: list[dict[str, Any]] = Field(default_factory=list)
    opportunities: list[dict[str, Any]] = Field(default_factory=list)
    threats: list[dict[str, Any]] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    scanned_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

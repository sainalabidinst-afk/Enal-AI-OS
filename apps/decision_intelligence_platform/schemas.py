"""
Unified schemas for Decision Intelligence Platform
===================================================

Unified Pydantic v2 models for the Decision Intelligence Platform consolidating:
- Decision Intelligence: Causal reasoning, scenario evaluation
- Digital Twin Engine: State tracking, simulation orchestration
- Cross Domain Graph: Entity resolution, knowledge graph construction
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ScenarioType(StrEnum):
    """Types of simulation scenarios."""

    WHAT_IF = "what_if"
    STRESS_TEST = "stress_test"
    MONTE_CARLO = "monte_carlo"
    SENSITIVITY = "sensitivity"
    OPTIMIZATION = "optimization"


class ScenarioRequest(BaseModel):
    """Request for scenario simulation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    description: str = ""
    scenario_type: ScenarioType = ScenarioType.WHAT_IF
    model_path: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    iterations: int = Field(default=1000, ge=1, le=100000)
    random_seed: int | None = None


class ScenarioResult(BaseModel):
    """Result of scenario simulation."""

    simulation_id: str = Field(default_factory=lambda: f"SIM-{uuid4().hex[:8]}")
    name: str
    scenario_type: ScenarioType
    iterations: int
    success: bool
    outcomes: dict[str, Any] = Field(default_factory=dict)
    statistics: dict[str, float] = Field(default_factory=dict)
    percentiles: dict[str, float] = Field(default_factory=dict)
    execution_time_seconds: float = 0.0
    completed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class CausalGraphRequest(BaseModel):
    """Request for causal graph construction/analysis."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    operation: str = Field(pattern="^(create|query|intervene|counterfactual)$")
    data_path: str
    variables: list[str] = Field(default_factory=list)
    interventions: dict[str, Any] | None = None
    counterfactual_query: dict[str, Any] | None = None
    graph_path: str | None = None


class CausalAnalysisResult(BaseModel):
    """Result of causal analysis."""

    analysis_id: str = Field(default_factory=lambda: f"CAUSAL-{uuid4().hex[:8]}")
    operation: str
    causal_effects: dict[str, float] = Field(default_factory=dict)
    confidence_intervals: dict[str, tuple[float, float]] = Field(default_factory=dict)
    counterfactual_results: dict[str, Any] = Field(default_factory=dict)
    graph_metrics: dict[str, float] = Field(default_factory=dict)
    completed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class TwinState(BaseModel):
    """Digital twin state representation."""

    entity_id: str
    entity_type: str
    state: dict[str, Any]
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    version: int = 1


class TwinSimulationRequest(BaseModel):
    """Request for digital twin simulation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    twin_id: str
    scenario: str
    duration_seconds: int = Field(default=3600, ge=1, le=86400)
    time_step_seconds: int = Field(default=60, ge=1, le=3600)
    initial_state: dict[str, Any] | None = None
    interventions: list[dict[str, Any]] = Field(default_factory=list)


class TwinSimulationResult(BaseModel):
    """Result of digital twin simulation."""

    simulation_id: str = Field(default_factory=lambda: f"DT-{uuid4().hex[:8]}")
    twin_id: str
    duration_seconds: int
    states: list[TwinState] = Field(default_factory=list)
    events: list[dict[str, Any]] = Field(default_factory=list)
    metrics: dict[str, float] = Field(default_factory=dict)
    completed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class EntityType(StrEnum):
    """Types of entities in cross-domain graph."""

    CONCEPT = "concept"
    ENTITY = "entity"
    EVENT = "event"
    PROCESS = "process"
    DOCUMENT = "document"
    PERSON = "person"
    ORGANIZATION = "organization"
    LOCATION = "location"
    PRODUCT = "product"


class EdgeType(StrEnum):
    """Types of edges in cross-domain graph."""

    RELATED_TO = "related_to"
    CAUSES = "causes"
    PART_OF = "part_of"
    INSTANCE_OF = "instance_of"
    SUBCLASS_OF = "subclass_of"
    LOCATED_IN = "located_in"
    PARTICIPATES_IN = "participates_in"
    CREATED_BY = "created_by"
    OWNED_BY = "owned_by"
    REFERENCES = "references"


class GraphConstructionRequest(BaseModel):
    """Request for cross-domain graph construction."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    data_sources: list[str] = Field(default_factory=list)
    entity_types: list[EntityType] = Field(default_factory=list)
    edge_types: list[EdgeType] = Field(default_factory=list)
    extraction_config: dict[str, Any] = Field(default_factory=dict)
    resolution_config: dict[str, Any] = Field(default_factory=dict)


class GraphConstructionResult(BaseModel):
    """Result of graph construction."""

    construction_id: str = Field(default_factory=lambda: f"GC-{uuid4().hex[:8]}")
    nodes_count: int = 0
    edges_count: int = 0
    entity_types: dict[str, int] = Field(default_factory=dict)
    edge_types: dict[str, int] = Field(default_factory=dict)
    connected_components: int = 0
    density: float = 0.0
    clustering_coefficient: float = 0.0
    completed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class GraphQueryRequest(BaseModel):
    """Request for graph query."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    query: str
    query_language: str = "cypher"  # cypher, gremlin, sparql
    parameters: dict[str, Any] = Field(default_factory=dict)
    limit: int = 100


class GraphQueryResult(BaseModel):
    """Result of graph query."""

    query_id: str = Field(default_factory=lambda: f"GQ-{uuid4().hex[:8]}")
    query: str
    results: list[dict[str, Any]] = Field(default_factory=list)
    execution_time_ms: float = 0.0
    result_count: int = 0
    executed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

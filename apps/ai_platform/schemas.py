"""
Unified schemas for AI Platform
================================

Unified Pydantic v2 models for the AI Platform consolidating:
- AI Engineer: RAG pipelines, LLMOps, prompt engineering, model deployment
- Data Scientist: ML pipelines, feature engineering, model training/evaluation
- AI Ethics: Fairness auditing, bias detection, explainability, model governance
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class ModelType(StrEnum):
    """Types of ML models."""

    LLM = "llm"
    CLASSIFICATION = "classification"
    REGRESSION = "regression"
    EMBEDDING = "embedding"
    MULTIMODAL = "multimodal"
    RL = "rl"


class RAGPipelineRequest(BaseModel):
    """Request for RAG pipeline creation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    documents_path: str | None = None
    chunk_size: int = 512
    chunk_overlap: int = 50
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    llm_model: str = "gpt-4"
    retrieval_top_k: int = 5
    vector_store: str = "chromadb"


class RAGPipelineResult(BaseModel):
    """Result of RAG pipeline creation."""

    pipeline_id: str = Field(default_factory=lambda: f"RAG-{uuid4().hex[:8]}")
    name: str
    status: str = "created"
    vector_store: str
    chunk_count: int = 0
    embedding_dimension: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class MLTrainingRequest(BaseModel):
    """Request for ML model training."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    experiment_name: str
    model_type: ModelType
    dataset_path: str
    target_column: str | None = None
    features: list[str] | None = None
    hyperparameters: dict[str, Any] = Field(default_factory=dict)
    validation_split: float = Field(default=0.2, ge=0.0, le=0.5)
    cross_validation_folds: int = 5
    optimization_metric: str = "accuracy"
    max_training_time_minutes: int = 60


class MLTrainingResult(BaseModel):
    """Result of ML model training."""

    run_id: str = Field(default_factory=lambda: f"RUN-{uuid4().hex[:8]}")
    experiment_name: str
    model_type: ModelType
    status: str = "completed"
    metrics: dict[str, float] = Field(default_factory=dict)
    best_model_path: str | None = None
    feature_importance: dict[str, float] = Field(default_factory=dict)
    training_time_seconds: float = 0.0
    completed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class FairnessAuditRequest(BaseModel):
    """Request for fairness/bias audit."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    model_path: str
    dataset_path: str
    protected_attributes: list[str]
    label_column: str
    prediction_column: str
    fairness_metrics: list[str] = Field(
        default_factory=lambda: [
            "demographic_parity",
            "equalized_odds",
            "equal_opportunity",
            "disparate_impact",
        ]
    )
    threshold: float = 0.1


class FairnessAuditResult(BaseModel):
    """Result of fairness/bias audit."""

    audit_id: str = Field(default_factory=lambda: f"AUDIT-{uuid4().hex[:8]}")
    model_path: str
    dataset_path: str
    protected_attributes: list[str]
    overall_fairness_score: float = Field(ge=0.0, le=1.0)
    metrics_results: dict[str, dict[str, Any]] = Field(default_factory=dict)
    violations: list[dict[str, Any]] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    completed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ModelDeploymentRequest(BaseModel):
    """Request for model deployment."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    model_path: str
    deployment_target: str = Field(pattern="^(kubernetes|vertex_ai|sagemaker|azure_ml|local)$")
    service_name: str
    replicas: int = 1
    resources: dict[str, Any] = Field(default_factory=dict)
    autoscaling: bool = True
    health_check_path: str = "/health"


class DeploymentResult(BaseModel):
    """Result of model deployment."""

    deployment_id: str = Field(default_factory=lambda: f"DEPLOY-{uuid4().hex[:8]}")
    model_path: str
    deployment_target: str
    service_url: str | None = None
    status: str = "deployed"
    replicas: int = 1
    endpoint: str | None = None
    deployed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

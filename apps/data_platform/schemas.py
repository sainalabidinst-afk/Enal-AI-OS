"""
Unified schemas for Data Platform
=================================

Unified Pydantic v2 models for the Data Platform consolidating:
- Data Engineer: ETL/ELT pipelines, data quality, streaming
- Database Engineer: Schema design, query optimization, migrations
- Business Intelligence: Dashboarding, KPI tracking, metric analysis
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class PipelineType(StrEnum):
    """Types of data pipelines."""

    BATCH = "batch"
    STREAMING = "streaming"
    CDC = "cdc"  # Change Data Capture
    ML_FEATURE = "ml_feature"


class DataSourceType(StrEnum):
    """Types of data sources."""

    POSTGRESQL = "postgresql"
    MYSQL = "mysql"
    MONGODB = "mongodb"
    REDIS = "redis"
    KAFKA = "kafka"
    KINESIS = "kinesis"
    S3 = "s3"
    GCS = "gcs"
    AZURE_BLOB = "azure_blob"
    REST_API = "rest_api"
    GRAPHQL = "graphql"
    FILE_CSV = "file_csv"
    FILE_PARQUET = "file_parquet"
    FILE_JSON = "file_json"


class PipelineRequest(BaseModel):
    """Request for data pipeline creation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    pipeline_type: PipelineType
    source: DataSourceType
    source_config: dict[str, Any]
    destination: DataSourceType
    destination_config: dict[str, Any]
    transformations: list[dict[str, Any]] = Field(default_factory=list)
    schedule: str | None = None  # Cron expression
    quality_checks: list[dict[str, Any]] = Field(default_factory=list)


class PipelineResult(BaseModel):
    """Result of pipeline creation."""

    pipeline_id: str = Field(default_factory=lambda: f"PIPE-{uuid4().hex[:8]}")
    name: str
    pipeline_type: PipelineType
    status: str = "created"
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class DataQualityRule(BaseModel):
    """Data quality rule definition."""

    rule_id: str = Field(default_factory=lambda: f"DQ-{uuid4().hex[:8]}")
    name: str
    description: str
    column: str
    rule_type: str = Field(pattern="^(not_null|unique|range|regex|custom)$")
    parameters: dict[str, Any] = Field(default_factory=dict)
    severity: str = Field(default="error", pattern="^(error|warning|info)$")


class DataQualityResult(BaseModel):
    """Result of data quality check."""

    check_id: str = Field(default_factory=lambda: f"DQC-{uuid4().hex[:8]}")
    rule_id: str
    table_name: str
    column_name: str
    passed: bool
    records_checked: int
    records_failed: int
    failure_rate: float = Field(ge=0.0, le=1.0)
    sample_failures: list[Any] = Field(default_factory=list)
    checked_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class SchemaMigrationRequest(BaseModel):
    """Request for database schema migration."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    source_db: str
    target_db: str
    migration_type: str = Field(pattern="^(create|alter|drop|rename|index)$")
    ddl_statements: list[str]
    rollback_statements: list[str] = Field(default_factory=list)
    dry_run: bool = True


class MigrationResult(BaseModel):
    """Result of schema migration."""

    migration_id: str = Field(default_factory=lambda: f"MIG-{uuid4().hex[:8]}")
    source_db: str
    target_db: str
    status: str = "completed"
    statements_executed: int = 0
    errors: list[str] = Field(default_factory=list)
    executed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class QueryOptimizationRequest(BaseModel):
    """Request for SQL query optimization."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    query: str
    database_type: str = Field(pattern="^(postgresql|mysql|sqlite|mssql|oracle)$")
    explain_plan: bool = True
    max_execution_time_ms: int = 30000


class QueryOptimizationResult(BaseModel):
    """Result of query optimization."""

    optimization_id: str = Field(default_factory=lambda: f"OPT-{uuid4().hex[:8]}")
    original_query: str
    optimized_query: str
    original_plan: dict[str, Any] | None = None
    optimized_plan: dict[str, Any] | None = None
    estimated_improvement_pct: float = 0.0
    recommendations: list[str] = Field(default_factory=list)
    analyzed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class DashboardRequest(BaseModel):
    """Request for dashboard creation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    description: str = ""
    data_sources: list[dict[str, Any]]
    widgets: list[dict[str, Any]]
    refresh_interval_seconds: int = 300
    tags: list[str] = Field(default_factory=list)


class DashboardResult(BaseModel):
    """Result of dashboard creation."""

    dashboard_id: str = Field(default_factory=lambda: f"DASH-{uuid4().hex[:8]}")
    name: str
    description: str
    widgets_count: int
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

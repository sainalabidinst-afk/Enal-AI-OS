"""
Unified schemas for Knowledge Platform
======================================

Unified Pydantic v2 models for the Knowledge Platform consolidating:
- Documentation Engineer: API docs, SDK generation, technical writing
- Knowledge Engineer: Ontology, knowledge graphs, RAG optimization
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class DocFormat(StrEnum):
    """Documentation output formats."""

    MARKDOWN = "markdown"
    HTML = "html"
    PDF = "pdf"
    OPENAPI = "openapi"
    ASYNCAPI = "asyncapi"
    GRAPHQL_SDL = "graphql_sdl"
    PROTOBUF = "protobuf"


class DocGenerationRequest(BaseModel):
    """Request for documentation generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    source_path: str
    output_format: DocFormat = DocFormat.MARKDOWN
    include_private: bool = False
    include_examples: bool = True
    version: str | None = None
    output_path: str | None = None
    template: str | None = None


class DocGenerationResult(BaseModel):
    """Result of documentation generation."""

    generation_id: str = Field(default_factory=lambda: f"DOC-{uuid4().hex[:8]}")
    source_path: str
    output_format: DocFormat
    files_generated: list[str] = Field(default_factory=list)
    total_pages: int = 0
    word_count: int = 0
    generated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    output_path: str | None = None


class SDKGenerationRequest(BaseModel):
    """Request for SDK generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    api_spec_path: str
    target_languages: list[str] = Field(
        default_factory=lambda: ["python", "typescript", "go", "java"]
    )
    package_name: str | None = None
    version: str = "1.0.0"
    output_dir: str | None = None
    include_tests: bool = True
    include_docs: bool = True


class SDKGenerationResult(BaseModel):
    """Result of SDK generation."""

    generation_id: str = Field(default_factory=lambda: f"SDK-{uuid4().hex[:8]}")
    languages: list[str]
    packages: dict[str, str] = Field(default_factory=dict)
    files_generated: list[str] = Field(default_factory=list)
    package_managers: dict[str, str] = Field(default_factory=dict)
    generated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class TechnicalWritingRequest(BaseModel):
    """Request for technical writing assistance."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    topic: str
    audience: str = "developer"  # developer, executive, end_user
    tone: str = "technical"  # technical, conversational, formal
    length: str = "medium"  # short, medium, long
    outline: list[str] | None = None
    references: list[str] = Field(default_factory=list)


class TechnicalWritingResult(BaseModel):
    """Result of technical writing assistance."""

    document_id: str = Field(default_factory=lambda: f"TW-{uuid4().hex[:8]}")
    content: str
    word_count: int
    readability_score: float | None = None
    sections: list[dict[str, Any]] = Field(default_factory=list)
    generated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class OntologyType(StrEnum):
    """Types of ontologies."""

    DOMAIN = "domain"
    APPLICATION = "application"
    TASK = "task"
    UPPER = "upper"


class OntologyRequest(BaseModel):
    """Request for ontology creation/management."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    ontology_type: OntologyType = OntologyType.DOMAIN
    domain: str
    description: str = ""
    classes: list[dict[str, Any]] = Field(default_factory=list)
    properties: list[dict[str, Any]] = Field(default_factory=list)
    relationships: list[dict[str, Any]] = Field(default_factory=list)
    namespace: str | None = None


class OntologyResult(BaseModel):
    """Result of ontology creation/management."""

    ontology_id: str = Field(default_factory=lambda: f"ONT-{uuid4().hex[:8]}")
    name: str
    ontology_type: OntologyType
    triples_count: int = 0
    classes_count: int = 0
    properties_count: int = 0
    serialized: dict[str, str] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class KnowledgeGraphRequest(BaseModel):
    """Request for knowledge graph operations."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    operation: str = Field(pattern="^(create|query|update|delete|reason)$")
    graph_name: str
    query: str | None = None
    triples: list[dict[str, Any]] = Field(default_factory=list)
    reasoning_rules: list[str] = Field(default_factory=list)


class KnowledgeGraphResult(BaseModel):
    """Result of knowledge graph operations."""

    operation_id: str = Field(default_factory=lambda: f"KG-{uuid4().hex[:8]}")
    graph_name: str
    operation: str
    result_count: int = 0
    triples: list[dict[str, Any]] = Field(default_factory=list)
    inferred_triples: list[dict[str, Any]] = Field(default_factory=list)
    execution_time_ms: float = 0.0
    executed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

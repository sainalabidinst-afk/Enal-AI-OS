"""
Unified schemas for Software Engineering Platform
==================================================

Unified Pydantic v2 models for the Software Engineering Platform consolidating:
- Code Engineer: Clean code generation, refactoring, design patterns
- Full Stack Engineer: Frontend/backend scaffolding, API design
- QA Engineer: Test automation, flaky detection, quality gates
"""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field


class Language(StrEnum):
    """Programming languages."""

    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    GO = "go"
    RUST = "rust"
    JAVA = "java"
    CSHARP = "csharp"
    CPP = "cpp"
    RUBY = "ruby"
    PHP = "php"
    SWIFT = "swift"
    KOTLIN = "kotlin"


class Framework(StrEnum):
    """Frameworks by language."""

    FASTAPI = "fastapi"
    DJANGO = "django"
    FLASK = "flask"
    EXPRESS = "express"
    NESTJS = "nestjs"
    NEXTJS = "nextjs"
    REACT = "react"
    VUE = "vue"
    SVELTE = "svelte"
    SPRING_BOOT = "spring_boot"
    DJANGO_REST = "django_rest"
    GIN = "gin"
    ECHO = "echo"
    ACTIX = "actix"
    AXUM = "axum"
    GORILLA = "gorilla"
    GIN_GONIC = "gin_gonic"
    ASPNET_CORE = "aspnet_core"
    DJANGO_NINJA = "django_ninja"
    FASTIFY = "fastify"
    KOA = "koa"
    HONO = "hono"


class CodeGenerationRequest(BaseModel):
    """Request for code generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    language: Language
    framework: Framework | None = None
    description: str
    requirements: list[str] = Field(default_factory=list)
    existing_code: str | None = None
    patterns: list[str] = Field(default_factory=list)
    include_tests: bool = True
    include_docs: bool = True
    style_guide: str | None = None


class CodeGenerationResult(BaseModel):
    """Result of code generation."""

    generation_id: str = Field(default_factory=lambda: f"GEN-{uuid4().hex[:8]}")
    language: Language
    framework: Framework | None = None
    files: dict[str, str] = Field(default_factory=dict)
    tests: dict[str, str] = Field(default_factory=dict)
    documentation: str | None = None
    dependencies: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class RefactoringRequest(BaseModel):
    """Request for code refactoring."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    source_code: str
    language: Language
    goals: list[str] = Field(
        default_factory=lambda: [
            "extract_method",
            "remove_duplication",
            "improve_naming",
            "reduce_complexity",
            "add_type_hints",
        ]
    )
    preserve_behavior: bool = True
    max_complexity: int | None = None


class RefactoringResult(BaseModel):
    """Result of code refactoring."""

    refactoring_id: str = Field(default_factory=lambda: f"REF-{uuid4().hex[:8]}")
    original_code: str
    refactored_code: str
    changes: list[dict[str, Any]] = Field(default_factory=list)
    metrics: dict[str, float] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ScaffoldRequest(BaseModel):
    """Request for project scaffolding."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    project_name: str
    language: Language
    framework: Framework
    features: list[str] = Field(default_factory=list)
    database: str | None = None
    orm: str | None = None
    auth: str | None = None
    testing: str | None = None
    ci_cd: str | None = None
    containerize: bool = True


class ScaffoldResult(BaseModel):
    """Result of project scaffolding."""

    scaffold_id: str = Field(default_factory=lambda: f"SCAF-{uuid4().hex[:8]}")
    project_name: str
    language: Language
    framework: Framework
    files: dict[str, str] = Field(default_factory=dict)
    structure: dict[str, Any] = Field(default_factory=dict)
    dependencies: list[str] = Field(default_factory=list)
    dev_dependencies: list[str] = Field(default_factory=list)
    commands: dict[str, str] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class TestGenerationRequest(BaseModel):
    """Request for test generation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    source_code: str
    language: Language
    framework: str = "pytest"
    test_types: list[str] = Field(default_factory=lambda: ["unit", "integration", "e2e"])
    coverage_target: float = Field(default=0.8, ge=0.0, le=1.0)
    include_mocks: bool = True
    include_fixtures: bool = True


class TestGenerationResult(BaseModel):
    """Result of test generation."""

    test_generation_id: str = Field(default_factory=lambda: f"TST-{uuid4().hex[:8]}")
    test_files: dict[str, str] = Field(default_factory=dict)
    estimated_coverage: float = Field(ge=0.0, le=1.0, default=0.0)
    test_count: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class QualityGateRequest(BaseModel):
    """Request for quality gate evaluation."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    project_path: str
    language: Language
    gates: list[str] = Field(
        default_factory=lambda: [
            "code_coverage",
            "complexity",
            "duplication",
            "security",
            "style",
            "type_checking",
        ]
    )
    thresholds: dict[str, float] = Field(default_factory=dict)


class QualityGateResult(BaseModel):
    """Result of quality gate evaluation."""

    gate_id: str = Field(default_factory=lambda: f"QG-{uuid4().hex[:8]}")
    project_path: str
    passed: bool
    results: dict[str, dict[str, Any]] = Field(default_factory=dict)
    overall_score: float = Field(ge=0.0, le=1.0, default=0.0)
    recommendations: list[str] = Field(default_factory=list)
    evaluated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

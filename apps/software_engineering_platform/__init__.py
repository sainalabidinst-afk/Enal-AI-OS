"""
Software Engineering Platform Capability Pack
==============================================

Consolidated software engineering platform integrating:
- Code Engineer: Clean code generation, refactoring, design patterns
- Full Stack Engineer: Frontend/backend scaffolding, API design
- QA Engineer: Test automation, flaky detection, quality gates
"""

from apps.software_engineering_platform.sub_capabilities.code_engineer import CodeEngineerEngine
from apps.software_engineering_platform.sub_capabilities.full_stack_engineer import (
    FullStackEngineerEngine,
)
from apps.software_engineering_platform.sub_capabilities.qa_engineer import QAEngineerEngine

__all__ = [
    "CodeEngineerEngine",
    "FullStackEngineerEngine",
    "QAEngineerEngine",
]

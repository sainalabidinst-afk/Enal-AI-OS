"""
Knowledge Platform Capability Pack
==================================

Consolidated knowledge platform integrating:
- Documentation Engineer: API docs, SDK generation, technical writing
- Knowledge Engineer: Ontology, knowledge graphs, RAG optimization
"""

from apps.knowledge_platform.sub_capabilities.documentation_engineer import (
    DocumentationEngineerEngine,
)
from apps.knowledge_platform.sub_capabilities.knowledge_engineer import KnowledgeEngineerEngine

__all__ = [
    "DocumentationEngineerEngine",
    "KnowledgeEngineerEngine",
]

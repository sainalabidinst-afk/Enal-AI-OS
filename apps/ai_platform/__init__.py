"""
AI Platform Capability Pack
===========================

Consolidated AI platform integrating:
- AI Engineer: RAG pipelines, LLMOps, prompt engineering, model deployment
- Data Scientist: ML pipelines, feature engineering, model training/evaluation
- AI Ethics: Fairness auditing, bias detection, explainability, model governance
"""

from apps.ai_platform.sub_capabilities.ai_engineer import AIEngineerEngine
from apps.ai_platform.sub_capabilities.ai_ethics import AIEthicsEngine
from apps.ai_platform.sub_capabilities.data_scientist import DataScientistEngine

__all__ = [
    "AIEngineerEngine",
    "DataScientistEngine",
    "AIEthicsEngine",
]

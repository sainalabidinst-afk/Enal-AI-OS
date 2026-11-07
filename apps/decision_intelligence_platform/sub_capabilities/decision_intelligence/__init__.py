"""
Decision Intelligence — shared reasoning layer for ECP.

Provides evidence-based, explainable, and auditable decision-making
across all Capability Packs. Acts as a cross-cutting cognitive service
without modifying Core.

Pipeline:
    DecisionRequest
        ↓
    EvidenceCollection (collect, validate, weight)
        ↓
    AlternativeGeneration (enumerate, filter)
        ↓
    RiskAnalysis (probability × impact)
        ↓
    TradeoffAnalysis (multi-objective, weighted)
        ↓
    DecisionScoring (composite score, rank)
        ↓
    ConfidenceEstimation (0-100%, calibration)
        ↓
    ExplanationGeneration (full chain)
        ↓
    DecisionHistory (Experience Memory)
        ↓
    DecisionResult
"""

from typing import Any

from apps.decision_intelligence_platform.sub_capabilities.decision_intelligence.debate_engine import DebateEngine, DebateResult, StrategyVote
from apps.decision_intelligence_platform.sub_capabilities.decision_intelligence.engine import DecisionIntelligenceEngine
from apps.decision_intelligence_platform.sub_capabilities.decision_intelligence.schemas import (
    Alternative,
    ConfidenceScore,
    DecisionOutcome,
    DecisionRecord,
    DecisionRequest,
    DecisionResult,
    EvidenceSource,
    EvidenceSourceType,
    Explanation,
    Objective,
    ObjectiveGoal,
    RiskProfile,
    RiskTolerance,
    TradeOff,
)
from apps.decision_intelligence_platform.sub_capabilities.decision_intelligence.simulation_engine import SimulationEngine, SimulationOutcome
from apps.decision_intelligence_platform.sub_capabilities.decision_intelligence.worker import DecisionIntelligenceWorker

from apps.base import BaseReferenceApp


class DecisionIntelligenceApp(BaseReferenceApp):
    name = "decision-intelligence"
    version = "1.0.0"
    description = "Evidence-based decision analysis and explainable reasoning"
    category = "decision-intelligence"
    pipeline = ["perception", "memory", "reasoning", "decision", "action"]

    def __init__(self) -> None:
        self.worker = DecisionIntelligenceWorker()

    async def run(self, user_input: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        task = dict(context or {})
        task.setdefault("context", user_input)
        return await self.worker.execute(task)


def get_app() -> DecisionIntelligenceApp:
    return DecisionIntelligenceApp()


__all__ = [
    "Alternative",
    "Any",
    "BaseReferenceApp",
    "ConfidenceScore",
    "DebateEngine",
    "DebateResult",
    "DecisionIntelligenceApp",
    "DecisionIntelligenceEngine",
    "DecisionIntelligenceWorker",
    "DecisionOutcome",
    "DecisionRecord",
    "DecisionRequest",
    "DecisionResult",
    "EvidenceSource",
    "EvidenceSourceType",
    "Explanation",
    "Objective",
    "ObjectiveGoal",
    "RiskProfile",
    "RiskTolerance",
    "SimulationEngine",
    "SimulationOutcome",
    "StrategyVote",
    "TradeOff",
    "get_app",
]

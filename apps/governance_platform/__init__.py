"""
Governance Platform Capability Pack
===================================

Consolidated governance platform integrating:
- Legal Advisor: Contract analysis, regulatory interpretation
- Compliance Officer: Audit automation, regulatory compliance (referenced from security_platform.compliance)
- AI Ethics: Fairness auditing, bias detection, explainability (referenced from security_platform.ai_ethics)
"""

from apps.governance_platform.sub_capabilities.legal_advisor import LegalAdvisorEngine
from apps.security_platform.sub_capabilities.ai_ethics import AIEthicsEngine

# Re-export from security_platform for unified governance interface
from apps.security_platform.sub_capabilities.compliance import ComplianceEngine

__all__ = [
    "LegalAdvisorEngine",
    "ComplianceEngine",
    "AIEthicsEngine",
]

"""
ECP Reference Applications
===========================

These 40 reference applications demonstrate ECP's capabilities and serve as
golden tests for the platform.

Consolidated into 18 Capability Packs (9 Domain Platform Packs + 9 Specialized Packs):

Domain Platform Packs (9):
  1. security_platform          - security_engineer, cybersecurity_analyst, reverse_engineer, devsecops, compliance
  2. infrastructure_platform    - devops_assistant, sre_engineer, cloud_architect, infrastructure_engineer
  3. ai_platform                - ai_engineer, data_scientist, ai_ethics
  4. data_platform              - data_engineer, database_engineer, business_intelligence
  5. software_engineering_platform - code_engineer, full_stack_engineer, qa_engineer
  6. business_platform          - business_analyst, finance_analyst, supply_chain_analyst, product_manager, innovation_strategist
  6. knowledge_platform         - documentation_engineer, knowledge_engineer
  7. governance_platform        - legal_advisor, compliance (from security), ai_ethics (from security)
  8. decision_intelligence_platform - digital_twin_engine, decision_intelligence, cross_domain_graph

Specialized Packs (9 - remain standalone):
  trading_analyst, network_engineer, reverse_engineer, voice_interaction,
  self_development, translator_expert, hse_specialist, digital_twin_engine, document_processing,
  observability, research_assistant, system_architect, scenario_simulator, organization, ui_ux_designer
"""

# ---------------------------------------------------------------------------
# Backward Compatibility Shim for apps.code_engineer
# Must be created BEFORE any sub_capability imports to intercept old imports.
# ---------------------------------------------------------------------------
import sys
import pkgutil

# Create the code_engineer compatibility namespace package
# This must be done BEFORE any sub_capability imports
if "apps.code_engineer" not in sys.modules:
    import sys
    import pkgutil
    from types import ModuleType

    # Create the code_engineer namespace package
    code_engineer_module = ModuleType("apps.code_engineer")
    code_engineer_module.__path__ = pkgutil.extend_path([], "apps.code_engineer")
    code_engineer_module.__package__ = "apps.code_engineer"
    
    # Import the new location and expose it
    from apps.software_engineering_platform.sub_capabilities.code_engineer import (
        CodeEngineerEngine,
        CodeEngineerApp,
        get_app,
    )
    
    # Add the new location to the path
    code_engineer_module.__path__ = pkgutil.extend_path(
        ["apps/software_engineering_platform/sub_capabilities/code_engineer"],
        "apps.code_engineer"
    )
    
    # Expose the main classes
    code_engineer_module.CodeEngineerEngine = CodeEngineerEngine
    code_engineer_module.CodeEngineerApp = CodeEngineerApp
    code_engineer_module.get_app = get_app
    code_engineer_module.__all__ = ["CodeEngineerEngine", "CodeEngineerApp", "get_app"]
    
    # Expose submodules by creating proxy modules
    import sys
    from importlib import import_module
    
    _submodules = [
        "analyzer", "architecture_models", "architecture_patterns", "architecture_reader",
        "clean_architecture", "cqrs_analysis", "ddd_analysis", "dependency_graph",
        "dependency_models", "event_sourcing_analysis", "import_resolver",
        "parser", "patch_generator", "performance", "refactoring_engine",
        "refactoring_models", "refactoring_rules", "regression_analyzer",
        "secure_coding", "security", "solid_analysis", "test_generator"
    ]
    
    for submodule in _submodules:
        try:
            submodule_obj = import_module(f"apps.software_engineering_platform.sub_capabilities.code_engineer.{submodule}")
            sys.modules[f"apps.code_engineer.{submodule}"] = submodule_obj
        except ImportError:
            pass
    
    sys.modules["apps.code_engineer"] = code_engineer_module

# Now import the rest
from importlib import import_module
from typing import Any

# from apps.base import BaseReferenceApp  # used in type hints only

# Legacy pack name -> (module_path, class_name) for backward compatibility
# Maps old pack names to their new locations in the consolidated platform structure
_DELEGATION_MAP: dict[str, tuple[str, str]] = {
    # Security Platform
    "security_engineer": (
        "apps.security_platform.sub_capabilities.security_engineer",
        "SecurityEngineerEngine",
    ),
    "cybersecurity_analyst": (
        "apps.security_platform.sub_capabilities.cybersecurity_analyst",
        "CybersecurityAnalystEngine",
    ),
    "reverse_engineer": ("apps.security_platform.sub_capabilities.reverse_engineer", "REAService"),
    "devsecops": ("apps.security_platform.sub_capabilities.devsecops", "DevSecOpsEngine"),
    "compliance_officer": (
        "apps.security_platform.sub_capabilities.compliance",
        "ComplianceEngine",
    ),
    "ai_ethics_pack": ("apps.security_platform.sub_capabilities.ai_ethics", "AIEthicsEngine"),
    "security_platform": ("apps.security_platform.app", "SecurityPlatformPack"),
    # Infrastructure Platform
    "devops_assistant": (
        "apps.infrastructure_platform.sub_capabilities.devops_assistant",
        "DevOpsAssistantEngine",
    ),
    "sre_engineer": (
        "apps.infrastructure_platform.sub_capabilities.sre_engineer",
        "SREEngineerEngine",
    ),
    "cloud_architect": (
        "apps.infrastructure_platform.sub_capabilities.cloud_architect",
        "CloudArchitectEngine",
    ),
    "infrastructure_engineer": (
        "apps.infrastructure_platform.sub_capabilities.infrastructure_engineer",
        "InfrastructureEngineerEngine",
    ),
    "infrastructure_platform": ("apps.infrastructure_platform.app", "InfrastructurePlatformPack"),
    # AI Platform
    "ai_engineer": ("apps.ai_platform.sub_capabilities.ai_engineer", "AIEngineerEngine"),
    "data_scientist": ("apps.ai_platform.sub_capabilities.data_scientist", "DataScientistEngine"),
    "ai_platform": ("apps.ai_platform.app", "AIPlatformPack"),
    # Data Platform
    "data_engineer": ("apps.data_platform.sub_capabilities.data_engineer", "DataEngineerEngine"),
    "database_engineer": (
        "apps.data_platform.sub_capabilities.database_engineer",
        "DatabaseEngineerEngine",
    ),
    "business_intelligence": (
        "apps.data_platform.sub_capabilities.business_intelligence",
        "BusinessIntelligenceEngine",
    ),
    "data_platform": ("apps.data_platform.app", "DataPlatformPack"),
    # Software Engineering Platform
    "code_engineer": (
        "apps.software_engineering_platform.sub_capabilities.code_engineer",
        "CodeEngineerEngine",
    ),
    "full_stack_engineer": (
        "apps.software_engineering_platform.sub_capabilities.full_stack_engineer",
        "FullStackEngineerEngine",
    ),
    "qa_engineer": (
        "apps.software_engineering_platform.sub_capabilities.qa_engineer",
        "QAEngineerEngine",
    ),
    "software_engineering_platform": (
        "apps.software_engineering_platform.app",
        "SoftwareEngineeringPlatformPack",
    ),
    # Business Platform
    "business_analyst": (
        "apps.business_platform.sub_capabilities.business_analyst",
        "BusinessAnalystEngine",
    ),
    "finance_analyst": (
        "apps.business_platform.sub_capabilities.finance_analyst",
        "FinanceAnalystEngine",
    ),
    "supply_chain_analyst": (
        "apps.business_platform.sub_capabilities.supply_chain_analyst",
        "SupplyChainAnalystEngine",
    ),
    "product_manager": (
        "apps.business_platform.sub_capabilities.product_manager",
        "ProductManagerEngine",
    ),
    "innovation_strategist": (
        "apps.business_platform.sub_capabilities.innovation_strategist",
        "InnovationStrategistEngine",
    ),
    "business_platform": ("apps.business_platform.app", "BusinessPlatformPack"),
    # Knowledge Platform
    "documentation_engineer": (
        "apps.knowledge_platform.sub_capabilities.documentation_engineer",
        "DocumentationEngineerEngine",
    ),
    "knowledge_engineer": (
        "apps.knowledge_platform.sub_capabilities.knowledge_engineer",
        "KnowledgeEngineerEngine",
    ),
    "knowledge_platform": ("apps.knowledge_platform.app", "KnowledgePlatformPack"),
    # Governance Platform
    "legal_advisor": (
        "apps.governance_platform.sub_capabilities.legal_advisor",
        "LegalAdvisorEngine",
    ),
    "governance_platform": ("apps.governance_platform.app", "GovernancePlatformPack"),
    # Decision Intelligence Platform
    "digital_twin_engine": (
        "apps.decision_intelligence_platform.sub_capabilities.digital_twin_engine",
        "DigitalTwinEngine",
    ),
    "decision_intelligence": (
        "apps.decision_intelligence_platform.sub_capabilities.decision_intelligence",
        "DecisionIntelligenceEngine",
    ),
    "cross_domain_graph": (
        "apps.decision_intelligence_platform.sub_capabilities.cross_domain_graph",
        "CrossDomainGraphEngine",
    ),
    "decision_intelligence_platform": (
        "apps.decision_intelligence_platform.app",
        "DecisionIntelligencePlatformPack",
    ),
    # Standalone Packs (remain unchanged)
    "trading_analyst": ("apps.trading_analyst.app", "TradingAnalystPack"),
    "network_engineer": ("apps.network_engineer.app", "NetworkEngineerPack"),
    "voice_interaction": ("apps.voice_interaction.app", "VoiceInteractionPack"),
    "self_development": ("apps.self_development.app", "SelfDevelopmentPack"),
    "translator_expert": ("apps.translator_expert.app", "TranslatorExpertPack"),
    "hse_specialist": ("apps.hse_specialist.app", "HSESpecialistPack"),
    "document_processing": ("apps.document_processing.app", "DocumentProcessingPack"),
    "observability": ("apps.observability.app", "ObservabilityPack"),
    "research_assistant": ("apps.research_assistant.app", "ResearchAssistantPack"),
    "system_architect": ("apps.system_architect.app", "SystemArchitectPack"),
    "scenario_simulator": ("apps.scenario_simulator.app", "ScenarioSimulatorPack"),
    "organization": ("apps.organization.app", "OrganizationPack"),
    "ui_ux_designer": ("apps.ui_ux_designer.app", "UIUXDesignerPack"),
}

_APPS_CACHE: dict[str, Any] = {}


def __getattr__(name: str) -> Any:
    """Lazy-load capability packs on first access (PEP 562)."""
    if name in _DELEGATION_MAP:
        module_path, class_name = _DELEGATION_MAP[name]
        module = import_module(module_path)
        return getattr(module, class_name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def get_app(name: str):
    """Get a reference application by name (lazy load on first access)."""
    if name in _DELEGATION_MAP:
        module_path, class_name = _DELEGATION_MAP[name]
        module = import_module(module_path)
        return getattr(module, class_name)
    return None


def list_apps() -> list[dict[str, str]]:
    """List all available reference applications (triggers lazy load)."""
    from apps import APPS

    return [
        {
            "name": APPS[pack].name if hasattr(APPS[pack], "name") else pack,
            "version": APPS[pack].version if hasattr(APPS[pack], "version") else "unknown",
            "description": getattr(APPS[pack], "description", ""),
            "category": getattr(APPS[pack], "category", ""),
        }
        for pack in _DELEGATION_MAP.keys()
    ]


def get_available_packs() -> list[str]:
    """Return list of available pack names."""
    return list(_DELEGATION_MAP.keys())


__all__ = ["APPS", "get_app", "list_apps", "get_available_packs"]


# Backwards compatibility: expose APPS as a lazy mapping-like object
class _APPSMapping:
    def __getitem__(self, key):
        if key in _DELEGATION_MAP:
            module_path, class_name = _DELEGATION_MAP[key]
            module = import_module(module_path)
            return getattr(module, class_name)
        raise KeyError(key)

    def __contains__(self, key):
        return key in _DELEGATION_MAP

    def keys(self):
        return _DELEGATION_MAP.keys()

    def values(self):
        return [get_app(k) for k in _DELEGATION_MAP.keys()]

    def items(self):
        return [(k, get_app(k)) for k in _DELEGATION_MAP.keys()]

    def __len__(self):
        return len(_DELEGATION_MAP)

    def __iter__(self):
        return iter(_DELEGATION_MAP.keys())

    def __repr__(self):
        return f"_APPSMapping({list(_DELEGATION_MAP.keys())})"


APPS = _APPSMapping()

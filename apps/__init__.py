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
# Module-level __getattr__ for dynamic submodule loading
# This allows `apps.code_engineer` to work as `apps.code_engineer`
# ---------------------------------------------------------------------------
def __getattr__(name: str):
    # Map of old pack names to their new locations
    _PACK_MAP = {
        # Platform packs
        "security_platform": "apps.security_platform",
        "infrastructure_platform": "apps.infrastructure_platform",
        "ai_platform": "apps.ai_platform",
        "data_platform": "apps.data_platform",
        "software_engineering_platform": "apps.software_engineering_platform",
        "business_platform": "apps.business_platform",
        "knowledge_platform": "apps.knowledge_platform",
        "governance_platform": "apps.governance_platform",
        "decision_intelligence_platform": "apps.decision_intelligence_platform",
        # Specialized packs (some moved, some standalone)
        "trading_analyst": "apps.trading_analyst",
        "network_engineer": "apps.network_engineer",
        "reverse_engineer": "apps.reverse_engineer",
        "voice_interaction": "apps.voice_interaction",
        "self_development": "apps.self_development",
        "translator_expert": "apps.translator_expert",
        "hse_specialist": "apps.hse_specialist",
        "digital_twin_engine": "apps.digital_twin_engine",
        "document_processing": "apps.document_processing",
        "observability": "apps.observability",
        "research_assistant": "apps.research_assistant",
        "system_architect": "apps.system_architect",
        "scenario_simulator": "apps.scenario_simulator",
        "organization": "apps.organization",
        "ui_ux_designer": "apps.ui_ux_designer",
        # Packs that moved into platforms
        "devops_assistant": "apps.infrastructure_platform.sub_capabilities.devops_assistant",
        "sre_engineer": "apps.infrastructure_platform.sub_capabilities.sre_engineer",
        "cloud_architect": "apps.infrastructure_platform.sub_capabilities.cloud_architect",
        "infrastructure_engineer": "apps.infrastructure_platform.sub_capabilities.infrastructure_engineer",
        "ai_engineer": "apps.ai_platform.sub_capabilities.ai_engineer",
        "data_scientist": "apps.ai_platform.sub_capabilities.data_scientist",
        "ai_ethics_pack": "apps.ai_platform.sub_capabilities.ai_ethics",
        "data_engineer": "apps.data_platform.sub_capabilities.data_engineer",
        "database_engineer": "apps.data_platform.sub_capabilities.database_engineer",
        "business_intelligence": "apps.data_platform.sub_capabilities.business_intelligence",
        "code_engineer": "apps.software_engineering_platform.sub_capabilities.code_engineer",
        "full_stack_engineer": "apps.software_engineering_platform.sub_capabilities.full_stack_engineer",
        "qa_engineer": "apps.software_engineering_platform.sub_capabilities.qa_engineer",
        "business_analyst": "apps.business_platform.sub_capabilities.business_analyst",
        "finance_analyst": "apps.business_platform.sub_capabilities.finance_analyst",
        "supply_chain_analyst": "apps.business_platform.sub_capabilities.supply_chain_analyst",
        "product_manager": "apps.business_platform.sub_capabilities.product_manager",
        "innovation_strategist": "apps.business_platform.sub_capabilities.innovation_strategist",
        "documentation_engineer": "apps.knowledge_platform.sub_capabilities.documentation_engineer",
        "knowledge_engineer": "apps.knowledge_platform.sub_capabilities.knowledge_engineer",
        "legal_advisor": "apps.governance_platform.sub_capabilities.legal_advisor",
        "compliance_officer": "apps.governance_platform.sub_capabilities.compliance",
        "ai_ethics_pack": "apps.governance_platform.sub_capabilities.ai_ethics",
        "digital_twin_engine": "apps.decision_intelligence_platform.sub_capabilities.digital_twin_engine",
        "decision_intelligence": "apps.decision_intelligence_platform.sub_capabilities.decision_intelligence",
        "cross_domain_graph": "apps.decision_intelligence_platform.sub_capabilities.cross_domain_graph",
    }
    
    if name in _PACK_MAP:
        import importlib
        return importlib.import_module(_PACK_MAP[name])
    
    # Try direct import for packs that weren't moved
    import importlib
    try:
        return importlib.import_module(f"apps.{name}")
    except ImportError:
        raise AttributeError(f"module 'apps' has no attribute '{name}'")

_PACK_MAP = {
    "devops_assistant": "apps.infrastructure_platform.sub_capabilities.devops_assistant",
    "sre_engineer": "apps.infrastructure_platform.sub_capabilities.sre_engineer",
    "cloud_architect": "apps.infrastructure_platform.sub_capabilities.cloud_architect",
    "infrastructure_engineer": "apps.infrastructure_platform.sub_capabilities.infrastructure_engineer",
    "ai_engineer": "apps.ai_platform.sub_capabilities.ai_engineer",
    "data_scientist": "apps.ai_platform.sub_capabilities.data_scientist",
    "ai_ethics_pack": "apps.ai_platform.sub_capabilities.ai_ethics",
    "data_engineer": "apps.data_platform.sub_capabilities.data_engineer",
    "database_engineer": "apps.data_platform.sub_capabilities.database_engineer",
    "business_intelligence": "apps.data_platform.sub_capabilities.business_intelligence",
    "code_engineer": "apps.software_engineering_platform.sub_capabilities.code_engineer",
    "full_stack_engineer": "apps.software_engineering_platform.sub_capabilities.full_stack_engineer",
    "qa_engineer": "apps.software_engineering_platform.sub_capabilities.qa_engineer",
    "business_analyst": "apps.business_platform.sub_capabilities.business_analyst",
    "finance_analyst": "apps.business_platform.sub_capabilities.finance_analyst",
    "supply_chain_analyst": "apps.business_platform.sub_capabilities.supply_chain_analyst",
    "product_manager": "apps.business_platform.sub_capabilities.product_manager",
    "innovation_strategist": "apps.business_platform.sub_capabilities.innovation_strategist",
    "documentation_engineer": "apps.knowledge_platform.sub_capabilities.documentation_engineer",
    "knowledge_engineer": "apps.knowledge_platform.sub_capabilities.knowledge_engineer",
    "legal_advisor": "apps.governance_platform.sub_capabilities.legal_advisor",
    "compliance_officer": "apps.governance_platform.sub_capabilities.compliance",
    "ai_ethics_pack": "apps.governance_platform.sub_capabilities.ai_ethics",
    "digital_twin_engine": "apps.decision_intelligence_platform.sub_capabilities.digital_twin_engine",
    "decision_intelligence": "apps.decision_intelligence_platform.sub_capabilities.decision_intelligence",
    "cross_domain_graph": "apps.decision_intelligence_platform.sub_capabilities.cross_domain_graph",
}

def __getattr__(name: str):
    if name in _PACK_MAP:
        import importlib
        return importlib.import_module(_PACK_MAP[name])
    
    # Try direct import for packs that weren't moved
    import importlib
    try:
        return importlib.import_module(f"apps.{name}")
    except ImportError:
        raise AttributeError(f"module 'apps' has no attribute '{name}'")
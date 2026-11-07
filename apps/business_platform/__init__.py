"""
Business Platform Capability Pack
=================================

Consolidated business platform integrating:
- Business Analyst: Process modeling, requirements engineering
- Finance Analyst: Financial modeling, risk analysis, forecasting
- Supply Chain Analyst: Logistics optimization, demand forecasting
- Product Manager: Roadmap management, backlog prioritization
- Innovation Strategist: Trend analysis, R&D portfolio management
"""

from apps.business_platform.sub_capabilities.business_analyst import BusinessAnalystEngine
from apps.business_platform.sub_capabilities.finance_analyst import FinanceAnalystEngine
from apps.business_platform.sub_capabilities.innovation_strategist import InnovationStrategistEngine
from apps.business_platform.sub_capabilities.product_manager import ProductManagerEngine
from apps.business_platform.sub_capabilities.supply_chain_analyst import SupplyChainAnalystEngine

__all__ = [
    "BusinessAnalystEngine",
    "FinanceAnalystEngine",
    "SupplyChainAnalystEngine",
    "ProductManagerEngine",
    "InnovationStrategistEngine",
]

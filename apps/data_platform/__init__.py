"""
Data Platform Capability Pack
=============================

Consolidated data platform integrating:
- Data Engineer: ETL/ELT pipelines, data quality, streaming
- Database Engineer: Schema design, query optimization, migrations
- Business Intelligence: Dashboarding, KPI tracking, metric analysis
"""

from apps.data_platform.sub_capabilities.business_intelligence import BusinessIntelligenceEngine
from apps.data_platform.sub_capabilities.data_engineer import DataEngineerEngine
from apps.data_platform.sub_capabilities.database_engineer import DatabaseEngineerEngine

__all__ = [
    "DataEngineerEngine",
    "DatabaseEngineerEngine",
    "BusinessIntelligenceEngine",
]

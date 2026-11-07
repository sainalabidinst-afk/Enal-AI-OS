"""
Code Engineer Compatibility Layer
==================================

This module provides backward compatibility for the old
`apps.code_engineer` imports by redirecting to the new
consolidated location at `apps.software_engineering_platform.sub_capabilities.code_engineer`.
"""

import sys
import pkgutil
from importlib import import_module

# Create the code_engineer namespace package with extended path
# This must be done before any other imports
__path__ = pkgutil.extend_path(
    __path__, 
    __name__
) + ["apps/software_engineering_platform/sub_capabilities/code_engineer"]

# Import the new module and expose its contents
from apps.software_engineering_platform.sub_capabilities.code_engineer import (
    CodeEngineerEngine,
    CodeEngineerApp,
    get_app,
)

# Re-export everything from the new module
from apps.software_engineering_platform.sub_capabilities.code_engineer import *

# Also expose submodules
from apps.software_engineering_platform.sub_capabilities.code_engineer import (
    analyzer,
    architecture_models,
    architecture_patterns,
    architecture_reader,
    clean_architecture,
    cqrs_analysis,
    ddd_analysis,
    dependency_graph,
    dependency_models,
    engine,
    event_sourcing_analysis,
    import_resolver,
    parser,
    patch_generator,
    performance,
    refactoring_engine,
    refactoring_models,
    refactoring_rules,
    regression_analyzer,
    secure_coding,
    security,
    solid_analysis,
    test_generator,
)

__all__ = [
    "CodeEngineerEngine",
    "CodeEngineerApp",
    "get_app",
]
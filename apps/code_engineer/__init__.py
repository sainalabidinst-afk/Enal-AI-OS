"""
Code Engineer Compatibility Layer
==================================

This module provides backward compatibility for the old
`apps.code_engineer` imports by redirecting to the new
consolidated location at `apps.software_engineering_platform.sub_capabilities.code_engineer`.
"""

import sys
from importlib import import_module
from types import ModuleType

_SUBMODULES = [
    "analyzer",
    "architecture_models",
    "architecture_patterns",
    "architecture_reader",
    "clean_architecture",
    "cqrs_analysis",
    "ddd_analysis",
    "dependency_graph",
    "dependency_models",
    "engine",
    "event_sourcing_analysis",
    "import_resolver",
    "parser",
    "patch_generator",
    "performance",
    "refactoring_engine",
    "refactoring_models",
    "refactoring_rules",
    "regression_analyzer",
    "secure_coding",
    "security",
    "solid_analysis",
    "test_generator",
]

# Ensure parent packages exist
import_module("apps")
import_module("apps.software_engineering_platform")
import_module("apps.software_engineering_platform.sub_capabilities")

# Import the actual code_engineer module
from apps.software_engineering_platform.sub_capabilities.code_engineer import (
    CodeEngineerEngine,
    CodeEngineerApp,
    get_app,
)

# Create a proper module with __getattr__ support
class _CodeEngineerModule(type(sys)):
    def __getattr__(self, name):
        if name in ("CodeEngineerEngine", "CodeEngineerApp", "get_app"):
            from apps.software_engineering_platform.sub_capabilities.code_engineer import (
                CodeEngineerEngine,
                CodeEngineerApp,
                get_app,
            )
            setattr(sys.modules["apps.code_engineer"], name, locals()[name])
            return locals()[name]
        
        if name in _SUBMODULES:
            submodule = import_module(
                f"apps.software_engineering_platform.sub_capabilities.code_engineer.{name}"
            )
            submodule = getattr(sys.modules["apps.software_engineering_platform.sub_capabilities.code_engineer"], name)
            sys.modules[f"apps.code_engineer.{name}"] = submodule
            return submodule
        
        raise AttributeError(f"module 'apps.code_engineer' has no attribute '{name}'")

# Create the code_engineer module
code_engineer_module = type(sys)("apps.code_engineer")
code_engineer_module.__path__ = []
code_engineer_module.__package__ = "apps.code_engineer"
code_engineer_module.__class__ = type("CodeEngineerModule", (type(sys),), {
    "__getattr__": lambda self, name: (
        getattr(sys.modules["apps.software_engineering_platform.sub_capabilities.code_engineer"], name)
        if hasattr(sys.modules["apps.software_engineering_platform.sub_capabilities.code_engineer"], name)
        else (getattr(__import__(f"apps.software_engineering_platform.sub_capabilities.code_engineer.{name}", fromlist=[name]), name) if name in _SUBMODULES else (_ for _ in ()).throw(AttributeError(f"module 'apps.code_engineer' has no attribute '{name}'")))
    )
}

# Pre-register all submodules
for sub in _SUBMODULES:
    try:
        submodule = import_module(f"apps.software_engineering_platform.sub_capabilities.code_engineer.{sub}")
        sys.modules[f"apps.code_engineer.{sub}"] = getattr(sys.modules["apps.software_engineering_platform.sub_capabilities.code_engineer"], sub)
    except ImportError:
        pass

# Ensure parent packages exist
import_module("apps")
import_module("apps.software_engineering_platform")
import_module("apps.software_engineering_platform.sub_capabilities")

# Export main classes
CodeEngineerEngine
CodeEngineerApp
get_app

sys.modules["apps.code_engineer"] = sys.modules[__name__]

from importlib import import_module
from typing import Any

# from apps.base import BaseReferenceApp  # used in type hints only
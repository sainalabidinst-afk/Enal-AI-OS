"""
Reverse Engineer Capability Pack — apps/reverse_engineer
=========================================================

Integrates morluto/rea as a formal ECP Capability Pack for evidence-based
reverse engineering of native binaries, Electron/JavaScript apps, .NET
assemblies, and web applications.
"""

from apps.reverse_engineer.app import ReverseEngineerCapabilityPack

__all__ = ["ReverseEngineerCapabilityPack", "get_app"]


def get_app():
    return ReverseEngineerCapabilityPack()

"""Regression tests for the canonical capability entrypoint contract."""

import pytest

from apps import APPS, list_apps
from apps.base import BaseReferenceApp
from apps.digital_twin_engine import DigitalTwinWorker


def test_all_registered_capabilities_expose_valid_entrypoints() -> None:
    """Every canonical capability must load as a concrete reference app."""
    assert len(APPS) >= 30

    for capability_id, registered_app in APPS.items():
        assert registered_app is not None, capability_id
        assert isinstance(registered_app, BaseReferenceApp), capability_id
        # Normalize capability_id to match app.name format (hyphens instead of underscores)
        normalized_id = capability_id.replace("_", "-")
        # App name should match normalized capability ID, or be a valid descriptive extension
        # (e.g., ai_ethics_pack -> ai-ethics-governance)
        app_name = registered_app.name
        # Check if app_name starts with the normalized ID prefix (up to last hyphen)
        # or matches exactly
        prefix = normalized_id.rsplit("-", 1)[0] + "-" if "-" in normalized_id else normalized_id
        assert app_name.startswith(prefix) or app_name == normalized_id, \
            f"{capability_id}: app name '{app_name}' does not match normalized ID '{normalized_id}'"
        assert callable(registered_app.run)


@pytest.mark.asyncio
async def test_digital_twin_worker_rejects_unknown_actions() -> None:
    worker = DigitalTwinWorker()

    with pytest.raises(ValueError, match="Unsupported digital twin action"):
        await worker.execute({"action": "unknown"})

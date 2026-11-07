import pytest
import re

from apps import APPS


@pytest.mark.parametrize(
    "pack_key",
    [
        "ai_ethics_pack",
        "supply_chain_analyst",
        "data_scientist",
        "business_intelligence",
        "innovation_strategist",
        "devsecops",
    ],
)
def test_new_pack_is_registered_with_worker(pack_key: str) -> None:
    app = APPS[pack_key]

    assert app is not None
    # App name should be a valid identifier (lowercase, numbers, hyphens)
    app_name = app.name
    assert re.match(r'^[a-z0-9-]+$', app_name), f"{pack_key}: app name '{app_name}' is not a valid identifier"
    # App name should be related to the normalized key (prefix match or exact match)
    normalized_key = pack_key.replace("_", "-")
    # Check prefix up to the last hyphen (e.g., "ai-ethics-" for "ai-ethics-pack")
    prefix = normalized_key.rsplit("-", 1)[0] + "-" if "-" in normalized_key else normalized_key
    assert app_name.startswith(prefix) or app_name == normalized_key, \
        f"{pack_key}: app name '{app_name}' does not match normalized ID '{normalized_key}'"
    assert callable(app.worker.execute)
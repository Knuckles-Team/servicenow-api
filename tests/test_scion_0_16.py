"""The connector serves the scion-sdk 0.16 line (CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013)."""

from __future__ import annotations

from pathlib import Path

import pytest
import tomllib
from scion_sdk.exceptions import RefusalError

ROOT = Path(__file__).resolve().parents[1]


def _scion_requirements(manifest: dict) -> list[str]:
    """Every scion-sdk requirement the manifest declares, across all groups."""
    project = manifest["project"]
    deps = list(project.get("dependencies", []))
    for group in project.get("optional-dependencies", {}).values():
        deps.extend(group)
    for group in manifest.get("dependency-groups", {}).values():
        deps.extend(group)
    return [dep for dep in deps if dep.startswith("scion-sdk")]


# spec: CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013
@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013")
def test_the_scion_sdk_0_16_line_is_served() -> None:
    manifest = tomllib.loads((ROOT / "pyproject.toml").read_text())
    requirements = _scion_requirements(manifest)
    assert requirements, "the connector declares no scion-sdk requirement"
    for requirement in requirements:
        assert ">=0.16.0" in requirement
        assert "<0.17" in requirement

    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    versions = [
        package["version"]
        for package in lock["package"]
        if package["name"] == "scion-sdk"
    ]
    assert versions, "the lock resolves no scion-sdk"
    assert all(version.startswith("0.16.") for version in versions)

    # The typed-refusal exception the served refusals ride on ships with 0.16.
    assert RefusalError("ACCESS_DENIED", "the served refusal").reason == "ACCESS_DENIED"

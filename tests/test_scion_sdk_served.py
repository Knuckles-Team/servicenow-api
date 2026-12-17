"""The connector runs on the scion-sdk it declares (CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013)."""

from __future__ import annotations

import tomllib
from importlib import metadata
from pathlib import Path

import pytest
from packaging.requirements import Requirement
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
def test_the_installed_scion_sdk_satisfies_every_declared_requirement() -> None:
    manifest = tomllib.loads((ROOT / "pyproject.toml").read_text())
    requirements = _scion_requirements(manifest)
    assert requirements, "the connector declares no scion-sdk requirement"
    installed = metadata.version("scion-sdk")
    for text in requirements:
        assert Requirement(text).specifier.contains(installed, prereleases=True), (text, installed)

    # The typed-refusal exception the served refusals ride on works on the installed SDK.
    assert RefusalError("ACCESS_DENIED", "the served refusal").reason == "ACCESS_DENIED"

"""CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.1 and R012.2: the CMDB server class rolls up to core:Machine."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ONTOLOGY = Path(__file__).resolve().parents[1] / "servicenow_api" / "ontology"
CMDB_SERVER = re.compile(r"^:CmdbServer a owl:Class ;(.*?)\.\s*$", re.M | re.S)


def _declaration() -> str:
    match = CMDB_SERVER.search((ONTOLOGY / "servicenow.ttl").read_text())
    assert match, "the pack declares :CmdbServer"
    return match.group(1)


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.1")
def test_cmdb_server_rolls_up_to_machine() -> None:
    declaration = _declaration()
    assert "core:ConfigurationItem" in declaration
    assert "core:Machine" in declaration
    assert "core:Server" not in declaration


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.2")
def test_roll_up_is_wired_into_the_pack() -> None:
    from importlib.resources import files

    packaged = files("servicenow_api").joinpath("ontology/servicenow.ttl")
    assert "core:Machine" in packaged.read_text()

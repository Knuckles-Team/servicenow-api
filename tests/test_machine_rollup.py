"""CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012: the CMDB server class rolls up to the machine class."""

from __future__ import annotations

from importlib import resources
from pathlib import Path

import pytest

rdflib = pytest.importorskip("rdflib")
CORE = "https://knuckles-team.github.io/ontology/core#"
ONTOLOGY = Path(__file__).resolve().parents[1] / "servicenow_api" / "ontology" / "servicenow.ttl"


def _graph() -> rdflib.Graph:
    graph = rdflib.Graph()
    graph.parse(ONTOLOGY)
    return graph


def _server(graph: rdflib.Graph) -> rdflib.URIRef:
    return next(s for s in graph.subjects(rdflib.RDF.type, rdflib.OWL.Class) if str(s).endswith("#CmdbServer"))


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.1")
def test_cmdb_server_rolls_up_to_machine() -> None:
    graph = _graph()
    parents = {str(o) for o in graph.objects(_server(graph), rdflib.RDFS.subClassOf)}
    assert parents == {CORE + "ConfigurationItem", CORE + "Machine"}


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.2")
def test_roll_up_is_wired_into_the_pack() -> None:
    packaged = resources.files("servicenow_api") / "ontology" / "servicenow.ttl"
    assert packaged.read_text(encoding="utf-8") == ONTOLOGY.read_text(encoding="utf-8")
    assert "core:Server" not in ONTOLOGY.read_text(encoding="utf-8").split("CmdbServer", 1)[1].split(".", 1)[0]

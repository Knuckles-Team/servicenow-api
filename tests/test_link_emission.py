"""ServiceNow records join the shared link keys (CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015)."""

from __future__ import annotations

import pytest
from scion_sdk.ingest import load_declaration
from scion_sdk.links.contracts import declaration_problem

from tests.link_sync_support import served_edges, sync_records

PACKAGE = "servicenow_api"
CONTROL_FIELD = "u_site_control"
BASE = {
    ("incidents", "incident-timeline-link", "anchor", "hasLinkKey"),
    ("change-requests", "incident-timeline-link", "anchor", "hasLinkKey"),
    ("business-services", "service-slo-link", "anchor", "hasLinkKey"),
    ("business-services", "customer-commitment-link", "anchor", "hasLinkKey"),
}


CONTROL = ("incidents", "control-evidence-link", "reference", "evidencesControl")
EXPECTED = BASE | {CONTROL}


@pytest.fixture
def control_field(monkeypatch: pytest.MonkeyPatch):
    """Declare the incident control field as an operator would, then restore the unset declaration."""
    import importlib

    from servicenow_api import connector_sources

    monkeypatch.setenv(connector_sources.CONTROL_FIELD_ENV, CONTROL_FIELD)
    importlib.reload(connector_sources)
    yield
    monkeypatch.delenv(connector_sources.CONTROL_FIELD_ENV)
    importlib.reload(connector_sources)


def _link_edges(declaration):
    return {
        (s.source_id, e.contract, e.role, e.relationship)
        for s in declaration.sources
        for e in s.edges
        if e.contract
    }


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
def test_the_control_edge_is_declared_only_when_the_operator_sets_the_field(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("SERVICENOW_CONTROL_FIELD", raising=False)
    assert _link_edges(load_declaration(PACKAGE)) == BASE
    from servicenow_api.connector_sources import control_edges

    assert control_edges(None) == control_edges("  ") == []
    (edge,) = control_edges(CONTROL_FIELD)
    assert edge["target_field"] == CONTROL_FIELD
    with pytest.raises(ValueError):
        control_edges("u_x; drop")


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
def test_the_four_contracts_are_declared_and_accepted_by_the_sdk(control_field) -> None:
    declaration = load_declaration(PACKAGE)
    assert _link_edges(declaration) == EXPECTED
    for source in declaration.sources:
        for edge in source.edges:
            if edge.contract:
                assert (
                    declaration_problem(
                        edge.contract, edge.role, source.record_type, edge.relationship
                    )
                    is None
                ), (source.source_id, edge.contract)


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
async def test_incidents_and_changes_share_the_number_key_nodes() -> None:
    report, _entities, relationships = await sync_records(
        PACKAGE,
        "incidents",
        [{"sys_id": "i1", "number": "INC0012345", "short_description": "down"}],
    )
    assert report.state == "completed" and report.link_refusals == 0
    assert {(r.relationship, r.target) for r in relationships} == {
        ("hasLinkKey", "linkkey:incident-timeline-link:incident:INC0012345")
    }
    _report, _e, changes = await sync_records(
        PACKAGE, "change-requests", [{"sys_id": "c1", "number": "CHG0000123"}]
    )
    assert {(r.relationship, r.target) for r in changes} == {
        ("hasLinkKey", "linkkey:incident-timeline-link:change:CHG0000123")
    }


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
async def test_an_incident_references_the_control_it_evidences(control_field) -> None:
    report, _e, relationships = await sync_records(
        PACKAGE,
        "incidents",
        [
            {
                "sys_id": "i2",
                "number": "INC0000002",
                CONTROL_FIELD: "ISO-27001:A.5.24",
            }
        ],
    )
    assert report.link_refusals == 0
    assert (
        "evidencesControl",
        "linkkey:control-evidence-link:control:iso-27001:A.5.24",
    ) in {(r.relationship, r.target) for r in relationships}


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
async def test_a_business_service_anchors_the_service_and_commitment_links() -> None:
    report, entities, relationships = await sync_records(
        PACKAGE,
        "business-services",
        [{"sys_id": "s1", "name": "Online Banking", "operational_status": "1"}],
    )
    assert report.state == "completed" and report.link_refusals == 0
    assert {(r.relationship, r.target) for r in relationships} == {
        ("hasLinkKey", "linkkey:service-slo-link:service:online-banking"),
        ("hasLinkKey", "linkkey:customer-commitment-link:service:online-banking"),
    }
    assert {e.node_type for e in entities} >= {"CmdbBusinessService", "LinkKey"}


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
async def test_an_unusable_value_refuses_its_edge_not_the_run(control_field) -> None:
    report, _e, relationships = await sync_records(
        PACKAGE,
        "incidents",
        [
            {"sys_id": "i3", "number": "INC0000003", CONTROL_FIELD: "bad"},
            {"sys_id": "i4", "number": "INC0000004"},
        ],
    )
    assert report.state == "completed" and report.submitted == 2
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code) == ("i3", "LINK_KEY_INVALID")
    assert {r.source.id for r in relationships} == {"i3", "i4"}


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015")
async def test_the_served_resources_declaration_carries_every_edge(
    control_field,
) -> None:
    served = {
        (sid, e.contract, e.role, e.relationship)
        for sid in ("incidents", "change-requests", "business-services")
        for e in await served_edges(PACKAGE, sid)
        if e.contract
    }
    assert served == EXPECTED

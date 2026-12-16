# CONN-SERVICENOW-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R002` | `tests/test_ontology_parent_link.py::test_ontology_joins_the_parent_graph` | The test parses each ontology and finds no orphan class beyond the pending list. |
| T-003 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R003` | `tests/test_ingest_sources.py::test_declares_ingestible_sources` | The declaration loads through the SDK, names the tool and the mapped record type, and the read-only annotation holds. |
| T-004 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R004` | `tests/test_cmdb_trm_ontology.py::test_new_classes_extend_their_parent` | No declared class is an orphan, every new type is a `schema_mappings` key and a shape target, and the edges name classes this ontology declares. |
| T-005 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R005` | `tests/test_cmdb_trm_ontology.py::test_ingest_sources_name_read_only_tools_and_mapped_types` | Every source names a read-only tool, the table named above and a mapped record type. |
| T-006 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R006` | `tests/test_cq_paths.py::test_shared_concepts_are_not_redeclared` | The test finds no shared-concept declaration, the incident domains, the host edge span and no null mapping. |
| T-007 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R007` | `tests/test_catalog_edges.py::test_every_declared_edge_is_an_ontology_property_of_its_record_type` | `tests/test_catalog_edges.py::test_every_declared_edge_is_an_ontology_property_of_its_record_type` and `::test_incident_references_become_owner_group_and_ci_edges` and `::test_change_and_knowledge_sources_read_their_tables_through_the_table_tool`. |
| T-008 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R008` | `tests/test_access_contracts.py::test_competency_contracts_certified` (planned) | Test: `tests/test_access_contracts.py::test_competency_contracts_certified` (L2) runs the connector ontology certification and validates each recording against its contract. |
| T-009 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R011` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-010 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-011 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-012 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-013 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-014 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-015 | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Machine roll-up proofs

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012`: `tests/test_ontology_parent_link.py::test_ontology_joins_the_parent_graph` (planned; the owning change adds the test)
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.1`: `tests/test_machine_rollup.py::test_cmdb_server_rolls_up_to_machine` (planned; the owning change adds the test)
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.2`: `tests/test_machine_rollup.py::test_roll_up_is_wired_into_the_pack` (planned; the owning change adds the test)
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.3`: `tests/test_ontology_parent_link.py::test_ontology_joins_the_parent_graph` (planned; the owning change adds the test)

## Row test entries

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015`: `tests/test_link_emission.py::test_the_control_edge_is_declared_only_when_the_operator_sets_the_field`, `tests/test_link_emission.py::test_the_four_contracts_are_declared_and_accepted_by_the_sdk` and `tests/test_link_emission.py::test_incidents_and_changes_share_the_number_key_nodes` and `tests/test_link_emission.py::test_an_incident_references_the_control_it_evidences` and `tests/test_link_emission.py::test_a_business_service_anchors_the_service_and_commitment_links` and `tests/test_link_emission.py::test_an_unusable_value_refuses_its_edge_not_the_run` and `tests/test_link_emission.py::test_the_served_resources_declaration_carries_every_edge` — the four contracts are declared, accepted by the SDK and served; numbers, service names and control references mint shared key nodes; an unusable value is refused for its edge only.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014` | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015` | a value with no usable key form: that edge is refused `LINK_KEY_INVALID` and counted; a record with no value emits no edge | none: the key functions ship in the SDK | n/a: the sync is one sequential read | the refused edge is left out and the record and its other edges are kept | the key node id is a pure function of the key, so a replay mints the same node | a key longer than the contract limit is refused like any unusable key | n/a: the row holds no credential | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015` (the bound tests fail when an edge, a role or a key rule changes) |
| `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016` | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017` | `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |

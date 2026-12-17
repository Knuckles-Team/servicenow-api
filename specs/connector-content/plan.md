# CONN-SERVICENOW-API-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

This plan states how `servicenow-api` delivers the rows of `CONN-SERVICENOW-API-CONNECTOR-CONTENT`. The live caller is the `servicenow-mcp` console script. The owner is the `servicenow_api` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

## Technical Context

- **Language/Version**: Python >=3.12, <3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, requests>=2.34.2)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 8 active row(s) in this spec

## Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

## Project Structure

- `pyproject.toml` (existing)
- `servicenow_api/__init__.py` (existing)
- `servicenow_api/ontology/servicenow.ttl` (existing)
- `tests/test_ontology_parent_link.py` (existing)
- `tests/test_ingest_sources.py` (existing)
- `tests/test_cmdb_trm_ontology.py` (existing)
- `tests/test_cq_paths.py` (existing)
- `tests/test_catalog_edges.py` (existing)
- `servicenow_api/ontology/access_contracts.ttl` (existing)
- `servicenow_api/mcp_server.py` (existing)
- `tests/test_default_content_surfaces.py` (new, planned)
- `tests/test_access_contracts.py` (new, planned)

## Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

## Phase 1: Design

### Machine roll-up design

1. **Owner.** servicenow-api owns its CMDB server class. Medulla owns the machine class.
2. **Cohesion.** The class parent and the parent-link test change together.
3. **Dependency direction.** The connector imports `scion_sdk.machine`, which imports the engine client. Nothing points upward.
4. **Interface depth.** none. The row adds no abstraction.
5. **Special cases.** The connector declares CMDB records as a source and has no server ingest, so no link exists.
6. **State.** none. The connector holds no lifecycle. The lifecycle machine belongs to medulla.
7. **Environment.** none. The roll-up and the link need no configuration.

### Summary

This plan states how `servicenow-api` delivers the rows of `CONN-SERVICENOW-API-CONNECTOR-CONTENT`. The live caller is the `servicenow-mcp` console script. The owner is the `servicenow_api` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

### Technical Context

- **Language/Version**: Python >=3.12, <3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, requests>=2.34.2)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 8 active row(s) in this spec

### Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

### Project Structure

- `pyproject.toml` (existing)
- `servicenow_api/__init__.py` (existing)
- `tests/test_ontology_parent_link.py` (existing)
- `tests/test_ingest_sources.py` (existing)
- `tests/test_cmdb_trm_ontology.py` (existing)
- `tests/test_cq_paths.py` (existing)
- `tests/test_catalog_edges.py` (existing)
- `servicenow_api/ontology/access_contracts.ttl` (existing)
- `servicenow_api/mcp_server.py` (existing)
- `tests/test_default_content_surfaces.py` (new, planned)
- `tests/test_access_contracts.py` (new, planned)

### Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

### Phase 1: Design

### Summary

This plan states how `servicenow-api` delivers the rows of `CONN-SERVICENOW-API-CONNECTOR-CONTENT`. The live caller is the `servicenow-mcp` console script. The owner is the `servicenow_api` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

### Technical Context

- **Language/Version**: Python >=3.12, <3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, requests>=2.34.2)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 8 active row(s) in this spec

### Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

### Project Structure

- `pyproject.toml` (existing)
- `servicenow_api/__init__.py` (existing)
- `tests/test_ontology_parent_link.py` (existing)
- `tests/test_ingest_sources.py` (existing)
- `tests/test_cmdb_trm_ontology.py` (existing)
- `tests/test_cq_paths.py` (existing)
- `tests/test_catalog_edges.py` (existing)
- `servicenow_api/ontology/access_contracts.ttl` (existing)
- `servicenow_api/mcp_server.py` (existing)
- `tests/test_default_content_surfaces.py` (new, planned)
- `tests/test_access_contracts.py` (new, planned)

### Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

### Phase 1: Design

### Architecture

`pyproject.toml` declares `servicenow-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `servicenow_api` from it.

### Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

### Complexity Tracking

None. The constitution check passed.

### Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

### Production caller chain

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R001`: `servicenow-mcp` in `pyproject.toml` runs `scion_sdk.cli:serve`, which builds the server from the `scion_sdk.connector` entry point `servicenow_api:connector` (`servicenow_api/__init__.py:10`); the SDK `Connector` then lists the packaged skills, ontology and prompts.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R008`: arbora `fleet.call` reaches the existing read tool of `servicenow_api/mcp_server.py`, whose result is validated against the `ac:AccessContract` rows declared in `servicenow_api/ontology/access_contracts.ttl`.

### Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.

### Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

### Complexity Tracking

None. The constitution check passed.

### Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

### Production caller chain

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R001`: `servicenow-mcp` in `pyproject.toml` runs `scion_sdk.cli:serve`, which builds the server from the `scion_sdk.connector` entry point `servicenow_api:connector` (`servicenow_api/__init__.py:10`); the SDK `Connector` then lists the packaged skills, ontology and prompts.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R008`: arbora `fleet.call` reaches the existing read tool of `servicenow_api/mcp_server.py`, whose result is validated against the `ac:AccessContract` rows declared in `servicenow_api/ontology/access_contracts.ttl`.

### Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.

## Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

## Complexity Tracking

None. The constitution check passed.

## Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

## Production caller chain

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R001`: `servicenow-mcp` in `pyproject.toml` runs `scion_sdk.cli:serve`, which builds the server from the `scion_sdk.connector` entry point `servicenow_api:connector` (`servicenow_api/__init__.py:10`); the SDK `Connector` then lists the packaged skills, ontology and prompts.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R002`: the SDK ontology loader reads `servicenow_api/ontology/` when the server builds the `connector` object (`servicenow_api/__init__.py:10`).
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R003`: the SDK source ingest runner reads `servicenow_api/connector_sources.py` and calls the named read-only tool.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R004`: the SDK ontology loader reads `servicenow_api/ontology/` when the server builds the `connector` object (`servicenow_api/__init__.py:10`).
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R005`: the SDK source ingest runner reads `servicenow_api/connector_sources.py` and calls the named read-only tool.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R006`: the SDK ontology loader reads `servicenow_api/ontology/` when the server builds the `connector` object (`servicenow_api/__init__.py:10`).
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R007`: the SDK source ingest runner reads `servicenow_api/connector_sources.py` and calls the named read-only tool; the runner writes the declared `EdgeSpec` edges.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R008`: arbora `fleet.call` reaches the existing read tool of `servicenow_api/mcp_server.py`, whose result is validated against the `ac:AccessContract` rows declared in `servicenow_api/ontology/access_contracts.ttl`.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016`: MCP `prompts/list` reaches `servicenow_api/prompts/servicenow-problem-manager.json`, which `servicenow_api/connector_contracts.py` binds to the problem, incident and knowledge tools through the `problem-manager` role and four existing links.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017`: MCP `prompts/list` -> `servicenow_api/prompts/cmdb_specialist.json` served by the SDK from the package.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R018`: MCP `prompts/list` -> `servicenow_api/prompts/incident_responder.json` served by the SDK from the package.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R019`: MCP `prompts/list` -> `servicenow_api/prompts/servicenow-change-manager.json` served by the SDK from the package.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R020`: MCP `prompts/list` -> `servicenow_api/prompts/servicenow-grc-analyst.json` served by the SDK from the package.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R021`: MCP `prompts/list` -> `servicenow_api/prompts/servicenow-mcp-operator.json` served by the SDK from the package.
- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R022`: MCP `prompts/list` -> `servicenow_api/prompts/servicenow-platform-developer.json` served by the SDK from the package.

## Cross-repo seams

- `CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.1` consumes the observer helper of `SCION-CENTRALIZED-CAPABILITIES-R057.1`. Contract: `contracts/machine-observer.md`.

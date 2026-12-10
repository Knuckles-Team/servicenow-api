# CONN-SERVICENOW-API-CONNECTOR-IDENTITY — The connector is filed under its fleet name

Owner: servicenow-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `PIPE-GATES-R010`.

## Purpose and user stories

The engine and arbora list a connector's tools and ingest under its fleet name. This connector's fleet name is `servicenow-mcp`. The spec also owns the OAuth grant selection: client-credentials and refresh-token are the preferred paths, and the password grant needs an explicit operator choice.

## Delivery mapping

Component: servicenow-api connector
Part: conn.business.servicenow-api — servicenow-api

Code: ../../servicenow_api/__init__.py

## Why a new spec

Searched `specs/` of `servicenow-api` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## User Scenarios & Testing

### User Story 1 - Fleet name (Priority: P1)

The fleet operator and the engine rely on this behaviour of `servicenow-api`: `pyproject.toml` declares `servicenow-mcp` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `servicenow-api` connector built from the default branch, **When** `tests/test_fleet_name.py::test_connector_name_is_the_fleet_name` runs, **Then** every connector name in the package is `servicenow-mcp`.

### User Story 2 - OAuth grant preference (Priority: P1)

The fleet operator relies on this behaviour of `servicenow-api`: client-credentials and refresh-token are the preferred OAuth grants, and the password grant runs only on an explicit operator choice with a rotation warning. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `servicenow-api` connector built from the default branch, **When** `tests/test_oauth_grant.py::test_preferred_grants_and_password_opt_in` runs, **Then** the preferred grants win, the password grant needs an explicit choice with a warning, and the three refusals raise with their codes.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.

## Requirements

- **FR-001**: Fleet name. Rows: `CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R001`.
- **FR-002**: OAuth grant preference. Rows: `CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R002`.

## Success Criteria

- **SC-001**: Every connector name in the package is `servicenow-mcp`. Rows: `CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R001`.
- **SC-002**: The preferred grants win, the password grant needs an explicit choice with a warning, and the three refusals raise with their codes. Rows: `CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R002`.

## Assumptions

- The `servicenow-api` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R001` | plan.md Production caller chain | T-001 | tests/test_fleet_name.py::test_connector_name_is_the_fleet_name |
| FR-002 | `CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R002` | requirements.md OAuth grant row | T-002 | tests/test_oauth_grant.py::test_preferred_grants_and_password_opt_in |

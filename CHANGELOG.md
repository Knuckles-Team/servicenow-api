# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.4.19] - 2026-12-03

### Added
- CMDB server class rolls up to core:Machine; bound default-content, HTML-reply and served-surface rows to proving tests.

## [2.4.18] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [2.4.17] - 2026-11-12

### Changed
- Declared the full connector surface: tool-use contracts for all 133 tools grouped by task, links from every skill and prompt, data locations, five business roles, an operator prompt and five business-role agent prompts.
- Removed the hand-written action-routed domain tools and the five template prompts; each API operation is one typed tool (the same 133 names).
- Raised scion-sdk to >=0.10.1.

## [2.4.16] - 2026-11-06

### Fixed
- The `cmdb_specialist` and `incident_responder` prompts and the CMDB and incident access contracts named condensed tools (`servicenow_cmdb`, `servicenow_incidents`, `servicenow_change_management`) that the server does not serve; they now name the served typed tools.

## [2.4.15] - 2026-11-06

### Fixed
- An HTML page served in place of a JSON API reply (a hibernating or unavailable instance, a login redirect) now raises `ServiceNowInstanceUnavailableError` naming the cause, instead of an opaque JSON decode error from every typed tool.

## [2.4.14] - 2026-10-30

### Changed
- Require `scion-sdk>=0.6.4,<0.7.0`; `uv.lock` relocked.

## [2.4.12] - 2026-10-27

### Changed
- Keep the canonical Pages publisher exclusive while releasing the G13 table-path fixes.

## [2.4.11] - 2026-10-25

### Fixed

- G13: the `change-requests` source reads the `change_request` table through `servicenow_get_table` (first 100 records,
  the sys_id, number, short_description, description, state, priority, cmdb_ci and sys_updated_on fields only), because
  `servicenow_get_change_requests` overran the MCP stream-size limit with or without a limit argument;
  `servicenow-knowledge` reads the `kb_knowledge` table the same way, because `servicenow_get_knowledge_articles` is
  refused by the instance. Both syncs ended failed with 0 records.
- The `incidents` source requests its reference fields without display values or links
  (`sysparm_display_value=false`, `sysparm_exclude_reference_link=true`), so the owner, group and CI edges read the
  referenced sys_id.
- Corrected the 2.4.10 changelog entry, which claimed its argument fix resolved the failed G13 syncs.

## [2.4.10] - 2026-10-24

### Added

- Owner, steward and CMDB edges on the ingest sources (SDK 0.5.5 `EdgeSpec`): incident to assignment group,
  assignee and CI; CI to owner, managing and support group; CI relationship to parent and child CI; change
  request to the CI it touches (CONN-SERVICENOW-API-CONNECTOR-CONTENT-R007). Requires `agent-connector-sdk>=0.5.5`.

### Fixed

- The `change-requests` source no longer passes `sysparm_limit`, and `servicenow-knowledge` reads `result.articles`
  (G13). Corrected in 2.4.11: the live probe showed this did not fix the failed syncs — `servicenow_get_change_requests`
  overruns the MCP stream-size limit with or without a limit argument, and `servicenow_get_knowledge_articles` is
  refused by the instance. The read-path fix ships in 2.4.11.

## [2.4.9] - 2026-10-24

### Changed
- Central connector migration: requires `agent-connector-sdk>=0.5.4`; server bootstrap, version, containers, ontology artifacts, security scaffold and pre-commit config are provided centrally.

## [2.4.8] - 2026-10-23

### Changed
- Requires `agent-connector-sdk>=0.4.1`; data sources are declared in code (`connector_sources`).

## [Unreleased]

## [1.19.0] - 2026-05-22

### Added
- Consolidated Action-Routed MCP tools pattern across all ServiceNow endpoints (e.g., `servicenow_change_management`, `servicenow_incidents`, `servicenow_cmdb`, etc.) to stay well below the 100-tool limit.
- Strict Pydantic V2 `@classmethod` signature validations for input params and responses.
- 100% test coverage across newly restructured action-routed tools, auth mechanisms, and graph subflows.

### Changed
- Refactored all method arguments to remove leading underscores, resolving Pyrefly linting issues and enabling precise LLM tool parameter inference.
- Replaced custom mock classes in the test suite with strict Pydantic model equivalents.
- Filtered dynamic namespace dictionary results in package standard `dir(servicenow_api)` to exclude private helper functions (symbols starting with `_`).

### Fixed
- Pydantic V2 `ValidationError` and `AttributeError` trace failures across the entire pytest coverage suite.
- Type annotations and signature matching for `get_mcp_instance` returning a 5-tuple.

## [1.6.56] - 2026-04-29

### Added
- Initial release

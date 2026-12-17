# CONN-SERVICENOW-API-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US2] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R002 Ontology joins the parent graph.
- [x] T003 [US3] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R003 Declared ingest sources.
- [x] T004 [US4] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R004 CMDB and TRM ontology.
- [x] T005 [US5] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R005 CMDB and TRM ingest sources.
- [x] T006 [US6] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R006 Competency-question paths.
- [x] T007 [US7] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R007 Owner, steward and CMDB edges.
- [x] T008 [US8] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R008 Declare access contracts for the competency reads of servicenow-api.
- [x] T009 [US9] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R009 An HTML reply is an error, not data.
- [x] T010 [US10] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R010 Prompts and access contracts name served tools.
- [x] T011 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R011 Pack extends only the core ontology.
- [ ] T012 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012 Machine roll-up (rollup).
- [ ] T013 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.1 Class rolls up to the machine class.
- [ ] T014 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.2 Wiring.
- [ ] T015 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R012.3 Hot-path proof: the pack roll-up reaches the core.
- [x] T016 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R013 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T017 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R014 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T018 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R015 ServiceNow records join the shared link keys.
- [ ] T019 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R016 A problem manager agent finds recurring incidents and proposes problem records, changing nothing until approved.
- [ ] T020 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R017 CMDB specialist agent: model, query and relate configuration items.
- [ ] T021 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R018 Incident responder agent: triage, drive and resolve incidents.
- [ ] T022 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R019 Change manager agent: plan, review and approve change requests.
- [ ] T023 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R020 GRC analyst agent: review knowledge, scans, accounts and business records for governance and risk.
- [ ] T024 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R021 Operator agent: operate the whole ServiceNow instance through its typed tools.
- [ ] T025 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R022 Platform developer agent: build, deploy and operate applications, records and imports.
- [ ] T026 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R024 The connector declares what it provides to the core.
- [ ] T027 [US1] CONN-SERVICENOW-API-CONNECTOR-CONTENT-R028 Every hand-written tool states its effect: read, write or destructive.

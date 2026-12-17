# Servicenow

[Pages](https://knuckles-team.github.io/servicenow-api/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=servicenow-api) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/servicenow-api)](https://pypi.org/project/servicenow-api/) [![License](https://img.shields.io/pypi/l/servicenow-api)](LICENSE) [![CI](https://github.com/Knuckles-Team/servicenow-api/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/servicenow-api/actions/workflows/connector.yml)

Work with ServiceNow incidents, problems, change requests, CMDB records and any table, and manage apps, plugins and update sets on an instance.

## What you can ask

- Which P1 incidents are open right now, and who is assigned to each?
- Open a change request to patch the payment servers and check it for scheduling conflicts.
- Which configuration items depend on the email server, and what is their lifecycle status?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Servicenow tools")`. Arbora serves this connector as the fleet server `servicenow-api`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `servicenow-api`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install servicenow-api
SERVICENOW_INSTANCE=https://yourcompany.service-now.com SERVICENOW_CLIENT_ID=your-client-id SERVICENOW_CLIENT_SECRET=your-client-secret servicenow-api --transport stdio
```

## Example

Returns incident records from your instance; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "servicenow-api",
        "tool": "servicenow_get_incidents",
        "arguments": {},
    },
)
```

## Tools by purpose

133 tools; 56 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Incidents | List, read, create, update and delete incidents. | `servicenow_create_incident`, `servicenow_delete_incident`, `servicenow_update_incident` |
| Problems | List, read, create, update and delete problem records. | `servicenow_create_problem`, `servicenow_delete_problem`, `servicenow_update_problem` |
| Change management | Create, read, update, approve and delete change requests and their tasks, check conflicts and risk, and use standard change templates. | `servicenow_approve_change_request`, `servicenow_calculate_standard_change_request_risk`, `servicenow_check_change_request_conflict`, `servicenow_create_change_request`, `servicenow_create_change_request_ci_association`, `servicenow_create_change_request_task`, `servicenow_delete_change_request`, `servicenow_delete_change_request_conflict_scan`, `servicenow_delete_change_request_task`, `servicenow_refresh_change_request_impacted_services`, `servicenow_update_change_request`, `servicenow_update_change_request_first_available`, `servicenow_update_change_request_task` |
| CMDB | Read, create, update and relate configuration items, and load records into the CMDB through an import set. | `servicenow_create_cmdb_instance`, `servicenow_create_cmdb_relation`, `servicenow_delete_cmdb_relation`, `servicenow_ingest_cmdb_data`, `servicenow_patch_cmdb_instance`, `servicenow_update_cmdb_instance` |
| CI lifecycle | Read and set the operational state of configuration items, manage their lifecycle actions and leases, and register operators. | `servicenow_add_ci_lifecycle_action`, `servicenow_delete_ci_lifecycle_action`, `servicenow_extend_ci_lifecycle_lease`, `servicenow_register_ci_lifecycle_operator`, `servicenow_set_ci_lifecycle_status`, `servicenow_unregister_ci_lifecycle_operator` |
| Tables and records | Read, add, update and delete records in any table, and read table statistics. | `servicenow_add_table_record`, `servicenow_delete_table_record`, `servicenow_patch_table_record`, `servicenow_update_table_record` |
| Import sets | Insert records into import sets and read their results. | `servicenow_insert_import_set`, `servicenow_insert_multiple_import_sets` |
| Attachments | Upload, read and delete file attachments on records. | `servicenow_delete_attachment`, `servicenow_upload_attachment` |
| Knowledge base | Read knowledge articles, including featured and most viewed ones, and their attachments. | none |
| DevOps | Check change control, read DevOps schemas and onboarding status, and register build artifacts. | `servicenow_register_devops_artifact` |
| Update sets | Create, preview, commit and back out update sets. | `servicenow_update_set_back_out`, `servicenow_update_set_commit`, `servicenow_update_set_commit_multiple`, `servicenow_update_set_create`, `servicenow_update_set_preview`, `servicenow_update_set_retrieve` |
| Apps and plugins | Install, publish and roll back applications and plugins, run batch installs and sync source control. | `servicenow_activate_plugin`, `servicenow_app_repo_install`, `servicenow_app_repo_publish`, `servicenow_app_repo_rollback`, `servicenow_apply_remote_source_control_changes`, `servicenow_batch_install`, `servicenow_import_repository`, `servicenow_rollback_plugin` |
| Scans and tests | Start instance scans and test suites and follow their progress. | `servicenow_combo_suite_scan`, `servicenow_full_scan`, `servicenow_point_scan`, `servicenow_run_test_suite`, `servicenow_suite_scan` |
| Service qualification and inventory | Create and read technical service qualifications and read or delete product inventory records. | `servicenow_check_service_qualification`, `servicenow_delete_product_inventory`, `servicenow_process_service_qualification_result` |
| Projects and costs | Create projects with their tasks and insert cost plans. | `servicenow_insert_cost_plans`, `servicenow_insert_project_tasks` |
| Flows | Read flow metadata and draw how flows and subflows relate as a Mermaid diagram. | `servicenow_workflow_to_mermaid` |
| Accounts and HR | Read accounts, HR profiles and activity subscriptions. | none |
| Email, metrics and classification | Send an e-mail, insert metric data and read data classification. | `servicenow_metricbase_insert`, `servicenow_send_email` |
| Raw requests and sign-in | Send any REST request or a batch of them, and refresh the sign-in token. | `servicenow_api_request`, `servicenow_batch_request`, `servicenow_refresh_auth_token` |
| Fluent app development | Scaffold, build, deploy and convert scoped apps with the ServiceNow SDK. | `servicenow_sdk_auth`, `servicenow_sdk_build`, `servicenow_sdk_dependencies`, `servicenow_sdk_deploy`, `servicenow_sdk_init`, `servicenow_sdk_transform` |
| Knowledge graph | Load incidents into the knowledge graph as typed nodes. | `servicenow_ingest_incidents` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `SERVICENOW_INSTANCE` | yes | Address of your instance (SERVICENOW_URL is read as well). |
| `SERVICENOW_CLIENT_ID` | yes | Client id of an OAuth application registry entry. |
| `SERVICENOW_CLIENT_SECRET` | yes | Client secret of that OAuth application. |
| `SERVICENOW_GRANT_TYPE` | no | Choose client_credentials, refresh_token or password; chosen automatically when a client id and secret are set. |
| `SERVICENOW_REFRESH_TOKEN` | no | Long-lived refresh token, for the refresh_token grant. |
| `SERVICENOW_USERNAME` | no | User name for basic or password sign-in. |
| `SERVICENOW_PASSWORD` | no | Password for that user. |
| `SERVICENOW_TLS_PROFILE` | no | Name of the TLS profile used to verify the instance certificate. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).

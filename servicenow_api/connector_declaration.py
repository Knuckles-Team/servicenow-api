"""What Servicenow provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Work with ServiceNow incidents, problems, change requests, CMDB records and any table, and manage apps, plugins and update sets on an instance.",
    asks=(
        "Which P1 incidents are open right now, and who is assigned to each?",
        "Open a change request to patch the payment servers and check it for scheduling conflicts.",
        "Which configuration items depend on the email server, and what is their lifecycle status?",
    ),
    example=ProfileExample(
        tool="servicenow_get_incidents",
        arguments={},
        text="Returns incident records from your instance; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Incidents",
            can_do="List, read, create, update and delete incidents.",
            tools=("servicenow_*_incident", "servicenow_get_incidents"),
        ),
        ProfilePurpose(
            purpose="Problems",
            can_do="List, read, create, update and delete problem records.",
            tools=("servicenow_*_problem", "servicenow_get_problems"),
        ),
        ProfilePurpose(
            purpose="Change management",
            can_do="Create, read, update, approve and delete change requests and their tasks, check conflicts and risk, and use standard change templates.",
            tools=("servicenow_*change_request*",),
        ),
        ProfilePurpose(
            purpose="CMDB",
            can_do="Read, create, update and relate configuration items, and load records into the CMDB through an import set.",
            tools=("servicenow_*cmdb*",),
        ),
        ProfilePurpose(
            purpose="CI lifecycle",
            can_do="Read and set the operational state of configuration items, manage their lifecycle actions and leases, and register operators.",
            tools=("servicenow_*ci_lifecycle*",),
        ),
        ProfilePurpose(
            purpose="Tables and records",
            can_do="Read, add, update and delete records in any table, and read table statistics.",
            tools=("servicenow_*_table*", "servicenow_get_stats"),
        ),
        ProfilePurpose(
            purpose="Import sets",
            can_do="Insert records into import sets and read their results.",
            tools=("servicenow_*import_set*",),
        ),
        ProfilePurpose(
            purpose="Attachments",
            can_do="Upload, read and delete file attachments on records.",
            tools=("servicenow_get_attachment", "servicenow_upload_attachment", "servicenow_delete_attachment"),
        ),
        ProfilePurpose(
            purpose="Knowledge base",
            can_do="Read knowledge articles, including featured and most viewed ones, and their attachments.",
            tools=("servicenow_get_*knowledge_article*",),
        ),
        ProfilePurpose(
            purpose="DevOps",
            can_do="Check change control, read DevOps schemas and onboarding status, and register build artifacts.",
            tools=("servicenow_*devops*",),
        ),
        ProfilePurpose(
            purpose="Update sets",
            can_do="Create, preview, commit and back out update sets.",
            tools=("servicenow_update_set_*",),
        ),
        ProfilePurpose(
            purpose="Apps and plugins",
            can_do="Install, publish and roll back applications and plugins, run batch installs and sync source control.",
            tools=(
                "servicenow_*_plugin", "servicenow_app_repo_*", "servicenow_batch_install*",
                "servicenow_batch_rollback", "servicenow_get_application",
                "servicenow_import_repository", "servicenow_apply_remote_source_control_changes",
            ),
        ),
        ProfilePurpose(
            purpose="Scans and tests",
            can_do="Start instance scans and test suites and follow their progress.",
            tools=(
                "servicenow_combo_suite_scan", "servicenow_full_scan", "servicenow_point_scan",
                "servicenow_suite_scan", "servicenow_instance_scan_progress",
                "servicenow_run_test_suite", "servicenow_progress",
            ),
        ),
        ProfilePurpose(
            purpose="Service qualification and inventory",
            can_do="Create and read technical service qualifications and read or delete product inventory records.",
            tools=("servicenow_*service_qualification*", "servicenow_*product_inventory"),
        ),
        ProfilePurpose(
            purpose="Projects and costs",
            can_do="Create projects with their tasks and insert cost plans.",
            tools=("servicenow_insert_cost_plans", "servicenow_insert_project_tasks"),
        ),
        ProfilePurpose(
            purpose="Flows",
            can_do="Read flow metadata and draw how flows and subflows relate as a Mermaid diagram.",
            tools=("servicenow_get_flow_metadata", "servicenow_collect_graph_for_roots", "servicenow_workflow_to_mermaid"),
        ),
        ProfilePurpose(
            purpose="Accounts and HR",
            can_do="Read accounts, HR profiles and activity subscriptions.",
            tools=("servicenow_get_account", "servicenow_get_hr_profile", "servicenow_get_activity_subscriptions"),
        ),
        ProfilePurpose(
            purpose="Email, metrics and classification",
            can_do="Send an e-mail, insert metric data and read data classification.",
            tools=("servicenow_send_email", "servicenow_metricbase_insert", "servicenow_get_data_classification"),
        ),
        ProfilePurpose(
            purpose="Raw requests and sign-in",
            can_do="Send any REST request or a batch of them, and refresh the sign-in token.",
            tools=("servicenow_api_request", "servicenow_batch_request", "servicenow_refresh_auth_token"),
        ),
        ProfilePurpose(
            purpose="Fluent app development",
            can_do="Scaffold, build, deploy and convert scoped apps with the ServiceNow SDK.",
            tools=("servicenow_sdk_*",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load incidents into the knowledge graph as typed nodes.",
            tools=("servicenow_ingest_incidents",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="SERVICENOW_INSTANCE",
            required=True,
            meaning="Address of your instance (SERVICENOW_URL is read as well).",
            example="https://yourcompany.service-now.com",
        ),
        ProfileSetting(
            name="SERVICENOW_CLIENT_ID",
            required=True,
            meaning="Client id of an OAuth application registry entry.",
            example="your-client-id",
        ),
        ProfileSetting(
            name="SERVICENOW_CLIENT_SECRET",
            required=True,
            meaning="Client secret of that OAuth application.",
            example="your-client-secret",
        ),
        ProfileSetting(
            name="SERVICENOW_GRANT_TYPE",
            required=False,
            meaning="Choose client_credentials, refresh_token or password; chosen automatically when a client id and secret are set.",
        ),
        ProfileSetting(
            name="SERVICENOW_REFRESH_TOKEN",
            required=False,
            meaning="Long-lived refresh token, for the refresh_token grant.",
            example="your-refresh-token",
        ),
        ProfileSetting(
            name="SERVICENOW_USERNAME",
            required=False,
            meaning="User name for basic or password sign-in.",
            example="integration.user",
        ),
        ProfileSetting(
            name="SERVICENOW_PASSWORD",
            required=False,
            meaning="Password for that user.",
            example="your-password",
        ),
        ProfileSetting(
            name="SERVICENOW_TLS_PROFILE",
            required=False,
            meaning="Name of the TLS profile used to verify the instance certificate.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Servicenow",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(id="itsm", tool="servicenow_get_incident"),
    ),
    dashboard=DashboardCard(widget_type="servicenow", name="ServiceNow", category="Business", icon="ticket", env_prefix="SERVICENOW"),
)

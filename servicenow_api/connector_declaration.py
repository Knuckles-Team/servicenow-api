"""What ServiceNow provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="ServiceNow",
    capabilities=(
        CapabilityClaim(id="itsm", tool="servicenow_get_incident"),
    ),
    dashboard=DashboardCard(widget_type="servicenow", name="ServiceNow", category="Business", icon="ticket", env_prefix="SERVICENOW"),
)

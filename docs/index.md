# ServiceNow

Connects ServiceNow so you can look up incidents and change requests, read configuration items, and open new change requests.

**Ask your agent**

- Which incidents are still open for the payments service?
- Show me the change requests approved for this weekend.
- Which servers depend on this database server?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="ServiceNow tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install servicenow-api
```

**What needs your approval.** Anything that changes data asks first, for example `create_incident`, `create_change_request`, `delete_change_request`, `create_change_request_task`.

## Overview

`servicenow-api` wraps the ServiceNow REST surface — Table API, Incident, Change
Management, CMDB, DevOps, Knowledge, CI/CD, and more — with a typed Python client and
exposes it three ways: as a Python API the operator import, as consolidated MCP tools an agent
calls, and as a Pydantic-AI A2A agent server. It provides:

- **`Api`** — a session-based ServiceNow REST client validated by Pydantic models,
  organized by ServiceNow domain (incident, change, CMDB, DevOps, knowledge, system).
- **Consolidated, action-routed MCP tools** — each ServiceNow domain is a single
  togglable tool module, minimizing token overhead and tool bloat in LLM contexts.
- **A graph-orchestrated A2A agent** — a Pydantic-AI agent server (console script
  `servicenow-agent`) with confidence-gated routing and an optional web interface.

Authentication supports both basic credentials (username / password with optional
OAuth client) and OIDC token delegation; the client remains inactive when credentials
are absent.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `Api` client, and the command line.
- :material-sitemap: **[Architecture](overview.md)** — the standardized agent-package pattern and MCP configuration.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:SNOW-*` registry.

</div>

## Quick start

```bash
pip install "servicenow-api[mcp]"
servicenow-mcp                   # stdio MCP server (default transport)
```

Connect it to a ServiceNow instance:

```bash
export SERVICENOW_INSTANCE=https://your-instance.service-now.com
export SERVICENOW_USERNAME=admin
export SERVICENOW_PASSWORD=your_password
servicenow-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, agent server, reverse proxy,
DNS).

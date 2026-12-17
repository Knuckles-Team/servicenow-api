"""Every hand-written tool states its effect (CONN-SERVICENOW-API-CONNECTOR-CONTENT-R023)."""

from __future__ import annotations

import asyncio
import importlib
import sys

import pytest
from scion_sdk.mcp.declared_effects import declared_effects

pytestmark = pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-CONTENT-R023")

PACKAGE = "servicenow_api"


def _served() -> dict:
    module = None
    try:
        module = importlib.import_module(f"{PACKAGE}.mcp_server")
    except ModuleNotFoundError as error:
        if error.name != f"{PACKAGE}.mcp_server":
            raise
    if module is not None and hasattr(module, "get_mcp_instance"):
        argv, sys.argv = sys.argv, [sys.argv[0]]
        try:
            built = module.get_mcp_instance()
        finally:
            sys.argv = argv
        mcp = next(x for x in (built if isinstance(built, tuple) else (built,)) if hasattr(x, "list_tools"))
    else:
        from scion_sdk.connector import build_server

        mcp = build_server(PACKAGE, command_args=[])[1]
    return {tool.name: tool for tool in asyncio.run(mcp.list_tools())}


def test_every_served_tool_states_read_only_destructive_or_an_effect() -> None:
    unstated = [
        name
        for name, tool in _served().items()
        if getattr(tool.annotations, "read_only_hint", None) is not True
        and getattr(tool.annotations, "destructive_hint", None) is None
        and not (tool.meta or {}).get("effect")
    ]
    assert unstated == []


def test_the_declared_effects_name_served_tools() -> None:
    assert set(declared_effects(PACKAGE)) <= set(_served())


def test_a_tool_declared_destructive_is_served_destructive() -> None:
    served = _served()
    for name, effect in declared_effects(PACKAGE).items():
        if effect == "destructive":
            assert served[name].annotations.destructive_hint is True

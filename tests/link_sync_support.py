"""Run one declared source through the real source sync runner against in-memory fakes.

Shared by the link-emission tests: the declaration is the connector's own, the
runner is the SDK's, and only the tool result, the engine and the checkpoint
store are stood in for.
"""

from __future__ import annotations

from collections.abc import Mapping
from types import SimpleNamespace
from typing import Any

from scion_sdk.ingest import ContractSource, load_declaration
from scion_sdk.ingest.source_sync import (
    SourceCheckpointState,
    SourceSyncReport,
    SourceSyncRunner,
)

CONTRACT = ContractSource(digest="a" * 64)


class _Session:
    """One tool result on the first call and an empty page after it."""

    def __init__(self, records: list[dict[str, Any]], path: str) -> None:
        self._records = records
        self._path = path
        self._calls = 0

    async def tool_is_read_only(self, name: str) -> bool:
        return True

    async def call_tool(self, name: str, arguments: Mapping[str, Any]) -> Any:
        self._calls += 1
        return _wrap(self._records if self._calls == 1 else [], self._path)


class _Ingest:
    def __init__(self) -> None:
        self.changes: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.changes.append(changes)
        return SimpleNamespace(batch_digest=f"digest-{len(self.changes)}")


class _Checkpoints:
    def __init__(self) -> None:
        self._stored: dict[tuple[str, str], tuple[SourceCheckpointState, int]] = {}

    async def load(self, connector: str, source_id: str) -> Any:
        return self._stored.get(
            (connector, source_id),
            (SourceCheckpointState(connector=connector, source_id=source_id), 0),
        )

    async def store(self, state: SourceCheckpointState, version: int) -> int:
        self._stored[(state.connector, state.source_id)] = (state, version + 1)
        return version + 1


def _wrap(records: list[dict[str, Any]], path: str) -> Any:
    """``records`` nested under the dotted ``path`` of the source's records_path."""
    result: Any = records
    for part in reversed([p for p in path.split(".") if p]):
        result = {part: result}
    return result


async def sync_records(
    package: str, source_id: str, records: list[dict[str, Any]]
) -> tuple[SourceSyncReport, list[Any], list[Any]]:
    """``(report, entities, relationships)`` of one full sync of ``source_id`` over ``records``."""
    spec = load_declaration(package).source(source_id)
    assert spec is not None, source_id
    session = _Session(records, spec.records_path)
    ingest = _Ingest()

    async def no_sleep(_seconds: float) -> None:
        return None

    runner = SourceSyncRunner(
        connector=package,
        server=package,
        session=session,
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=CONTRACT,
        sleep=no_sleep,
    )
    report = await runner.sync(spec, mode="full")
    entities = [e for changes in ingest.changes for e in changes.entities]
    relationships = [r for changes in ingest.changes for r in changes.relationships]
    return report, entities, relationships


async def served_edges(package: str, source_id: str) -> tuple[Any, ...]:
    """The edges of ``source_id`` as the served ``connector://resources`` declares them.

    Reads the resource end to end through the in-process server and parses it
    again, so a declaration that cannot be served or read back fails here.
    """
    from fastmcp import Client
    from scion_sdk.connector import build_server
    from scion_sdk.manifest.sources import IngestSourceDeclaration

    _, mcp = build_server(
        package, command_args=["--transport", "stdio", "--auth-type", "none"]
    )
    async with Client(mcp) as client:
        contents = await client.read_resource("connector://resources")
    declaration = IngestSourceDeclaration.model_validate_json(contents[0].text)
    source = declaration.source(source_id)
    assert source is not None, source_id
    return source.edges

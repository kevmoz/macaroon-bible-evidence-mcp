#!/usr/bin/env python3
"""Read-only handshake and tool-surface check for the hosted Faith Evidence MCP."""
from __future__ import annotations

import argparse
import os
import sys

import requests


EXPECTED_TOOLS = (
    "faith_scripture_lookup",
    "faith_passage_context_preview",
    "faith_passage_compare_preview",
    "faith_cross_references_preview",
    "faith_scripture_search_preview",
    "faith_topic_guide_preview",
    "faith_services_list",
    "faith_services_search",
    "faith_service_detail",
    "faith_service_evidence",
    "faith_service_page",
)
DEFAULT_ENDPOINT = "https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/"


def check(protocol: str, endpoint: str) -> int:
    headers = {
        "Accept": "application/json, text/event-stream",
        "Content-Type": "application/json",
    }
    initialize = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": protocol,
            "capabilities": {},
            "clientInfo": {"name": "macaroon-bible-evidence-verifier", "version": "1"},
        },
    }

    with requests.Session() as session:
        response = session.post(endpoint, headers=headers, json=initialize, timeout=(5, 20))
        response.raise_for_status()
        if "application/json" not in response.headers.get("content-type", "").lower():
            raise RuntimeError("initialize did not return JSON")
        initialized = response.json()
        result = initialized.get("result")
        if not isinstance(result, dict):
            raise RuntimeError("initialize response is missing result")
        negotiated = result.get("protocolVersion")
        if not isinstance(negotiated, str):
            raise RuntimeError("initialize response is missing protocolVersion")
        if negotiated != protocol:
            raise RuntimeError(
                f"server negotiated {negotiated!r}, requested {protocol!r}"
            )

        session_id = response.headers.get("Mcp-Session-Id")
        if not session_id:
            raise RuntimeError("initialize response is missing Mcp-Session-Id")
        session_headers = {
            **headers,
            "Mcp-Session-Id": session_id,
            "MCP-Protocol-Version": negotiated,
        }
        acknowledged = session.post(
            endpoint,
            headers=session_headers,
            json={"jsonrpc": "2.0", "method": "notifications/initialized"},
            timeout=(5, 20),
        )
        if acknowledged.status_code != 202:
            raise RuntimeError(f"initialized notification returned {acknowledged.status_code}")

        listing = session.post(
            endpoint,
            headers=session_headers,
            json={"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            timeout=(5, 20),
        )
        listing.raise_for_status()
        if "application/json" not in listing.headers.get("content-type", "").lower():
            raise RuntimeError("tools/list did not return JSON")
        tools = listing.json().get("result", {}).get("tools")
        if not isinstance(tools, list):
            raise RuntimeError("tools/list response is missing tools")

    names = tuple(tool.get("name") for tool in tools)
    if names != EXPECTED_TOOLS:
        raise RuntimeError(f"tool names or order differ: {names!r}")
    for tool in tools:
        schema = tool.get("inputSchema")
        annotations = tool.get("annotations") or {}
        if not isinstance(schema, dict) or schema.get("type") != "object":
            raise RuntimeError(f"{tool['name']} has no object input schema")
        if annotations.get("readOnlyHint") is not True:
            raise RuntimeError(f"{tool['name']} is not declared read-only")
        if annotations.get("destructiveHint") is not False:
            raise RuntimeError(f"{tool['name']} has an unsafe destructive hint")

    print(f"endpoint: {endpoint}")
    print(f"requested protocol: {protocol}")
    print(f"negotiated protocol: {negotiated}")
    print(f"server: {result.get('serverInfo', {})}")
    print(f"tools: {len(tools)}")
    for tool in tools:
        schema = tool["inputSchema"]
        print(f"- {tool['name']}: {', '.join(schema.get('properties', {})) or '(no inputs)'}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--protocol",
        default="2025-06-18",
        help="MCP protocol version to negotiate (default: 2025-06-18)",
    )
    parser.add_argument(
        "--endpoint",
        default=os.environ.get("MACAROON_BIBLE_EVIDENCE_MCP_URL", DEFAULT_ENDPOINT),
    )
    args = parser.parse_args()
    try:
        return check(args.protocol, args.endpoint)
    except (requests.RequestException, RuntimeError, ValueError) as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

# Protocol compatibility and live verification

## Current hosted observations

The hosted endpoint is
`https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/`. On 2026-12-25,
MCP initialize and `tools/list` succeeded when requesting protocol versions
`2025-06-18` and `2025-11-25`. The server negotiated the requested version in
both checks and returned the same ordered list of 11 tools. The observed
handshake `serverInfo.version` was `0.3.0`.

The Python package metadata is `0.3.0`; `server.json` currently declares
registry version `0.3.1`. These values come from separate surfaces and are
reported as observed. The registry manifest value is not evidence of a
published package or hosted release.

## Capabilities

All tools have closed object input schemas and structured object output
schemas. They declare `readOnlyHint: true`, `destructiveHint: false`,
`idempotentHint: true`, and `openWorldHint: false`. The HTTP client issues
bounded JSON POST requests to a fixed set of public API paths, rejects
redirects and non-JSON responses, and caps response bodies at 1 MiB. It has no
wallet, payment, shell execution, or write API.

## Repeatable checks

Run automated local regression tests:

```bash
python -m pip install -e '.[test]'
python -m pytest
```

Run the read-only production handshake check (requires `requests`):

```bash
python -m pip install requests
python scripts/verify_live_server.py --protocol 2025-06-18
python scripts/verify_live_server.py --protocol 2025-11-25
```

The live verifier performs only `initialize`, the initialized notification,
and `tools/list`. It does not call a Bible or service tool. CI runs local
contract tests and does not depend on production availability.

## Supported client transport

The service advertises Streamable HTTP at the endpoint above and stdio for
local package use. Protocol support is recorded only for the two versions
verified above. Re-run the verifier before extending this list.

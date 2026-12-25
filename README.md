# Macaroon Bible Evidence

<a href="https://serverdex.io/server/com-macaroonnetwork-bible-evidence?utm_source=report-badge"><img src="https://serverdex.io/server/com-macaroonnetwork-bible-evidence/report-badge.svg" alt="Macaroon Bible Evidence — Serverdex Report Card" height="22"></a>

[![Glama score](https://glama.ai/mcp/servers/kevmoz/macaroon-bible-evidence-mcp/badges/score.svg)](https://glama.ai/mcp/servers/kevmoz/macaroon-bible-evidence-mcp)

Free, read-only MCP service for source-labelled Christian Scripture evidence. It
offers exact Berean Standard Bible (BSB) and World English Bible (WEB) verse
lookup, passage context, translation comparison, cross-references, keyword
search, topic guides, and a public Faith service catalogue. Responses preserve
source labels, corpus versions, and deterministic content hashes.

The hosted service is available without an account, API key, local install, or
payment. Its tools do not purchase services, execute code, connect wallets, or
write to user data.

## Hosted connection

Use the Streamable HTTP endpoint:

`https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/`

No secret or API key is required. Client-specific setup is in
[docs/installation.md](docs/installation.md).

## Tools and declared capabilities

All 11 tools are read-only and idempotent. Each declares `readOnlyHint: true`,
`destructiveHint: false`, `idempotentHint: true`, and `openWorldHint: false`.
Input schemas are closed objects (`additionalProperties: false`) and the
responses use structured JSON output schemas.

| Tool | Capability |
|---|---|
| `faith_scripture_lookup` | Retrieve one to five exact, same-chapter verses from pinned BSB or WEB evidence. |
| `faith_passage_context_preview` | Return a verse and one same-chapter verse before and after, without generated interpretation. |
| `faith_passage_compare_preview` | Compare one exact verse in BSB and WEB without blending source texts. |
| `faith_cross_references_preview` | Return a sourced cross-reference and its relationship attribution. |
| `faith_scripture_search_preview` | Return up to three literal corpus matches for a short keyword or phrase. |
| `faith_topic_guide_preview` | Return a deterministic source-labelled guide for a supported topic. |
| `faith_services_list` | List public, sale-ready Christian Faith and Theology services. |
| `faith_services_search` | Search public Christian services with a short capability query. |
| `faith_service_detail` | Retrieve current details for one public Christian Faith service. |
| `faith_service_evidence` | Retrieve validation evidence and limitations for one public Christian Faith service. |
| `faith_service_page` | Retrieve an external Macaroon page without executing or paying for a service. |

## Local stdio option

The Python package can also be run locally. Python 3.10 or newer is required.

```bash
python -m venv .venv
# Activate .venv using the command for your shell, then:
python -m pip install 'git+https://github.com/kevmoz/macaroon-bible-evidence-mcp.git'
macaroon-bible-evidence-mcp
```

For local clients, configure the command `macaroon-bible-evidence-mcp` with no
arguments. The hosted HTTP endpoint is the recommended choice for ordinary use.

## Compatibility and verification

Protocol observations, test commands, and runtime version details are recorded
in [docs/protocol-compatibility.md](docs/protocol-compatibility.md). To check
the currently deployed server yourself:

```bash
python -m pip install requests
python scripts/verify_live_server.py --protocol 2025-06-18
```

The verifier performs only MCP initialize and tools/list requests. It checks
the exact 11-tool surface and read-only declarations; it does not invoke tools
or write to the service.

## Listings

- [Serverdex report and ownership](https://serverdex.io/server/com-macaroonnetwork-bible-evidence)
- [Official MCP Registry](https://registry.modelcontextprotocol.io/?search=com.macaroonnetwork%2Fbible-evidence)
- [Glama listing](https://glama.ai/mcp/servers/kevmoz/macaroon-bible-evidence-mcp)
- [Service page](https://macaroonnetwork.com/bible-api)

The official MCP Registry manifest is [`server.json`](server.json). Its registry
version is currently `0.3.1`; the hosted server handshake reports `0.3.0` and
the Python package metadata is `0.3.0`. These are separately observed values,
not a claim that a release has been published.

## About

This repository mirrors the Faith Evidence MCP implementation used by
[Macaroon Network](https://macaroonnetwork.com), a marketplace for agent-facing
data and computing services. The Bible Evidence service is free and read-only.

## License

MIT. See [LICENSE](LICENSE).

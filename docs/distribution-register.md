# Commercial distribution register

Snapshot refreshed 2026-12-25 from the [public Serverdex v1 API](https://serverdex.io/api/v1/servers),
the Official MCP Registry, and public directory pages. This tracks public
evidence and observed adoption signals; it does not expose private publisher
claim state or private directory analytics.

## Existing Serverdex records

| Service | Existing listing | Ownership field | Latest public live check | Adoption signals |
|---|---|---|---|---|
| Macaroon Network | [com-macaroonnetwork-mcp-server](https://serverdex.io/server/com-macaroonnetwork-mcp-server) | `verified=false`, `owner=null` | Registry sourced, stdio; no remote health check exposed. | 0 GitHub stars, 0 forks; repository push recorded 2026-12-21. |
| Bible Evidence | [com-macaroonnetwork-bible-evidence](https://serverdex.io/server/com-macaroonnetwork-bible-evidence) | `verified=false`, `owner=null` | Serverdex: `working`, 260 ms, protocol `2025-06-18`, 11 tools, checked 2026-12-24. Independent initialize/tools/list check on 2026-12-25 negotiated both `2025-06-18` and `2025-11-25`, with 11 tools. | 0 GitHub stars, 0 forks; Serverdex source snapshot still recorded repository push 2026-11-24. |
| UK Logistics Operator Risk Check | [com-macaroonnetwork-uk-logistics-operator-risk-check-v1](https://serverdex.io/server/com-macaroonnetwork-uk-logistics-operator-risk-check-v1) | `verified=false`, `owner=null` | Registry sourced, stdio; no remote health check exposed. | 0 GitHub stars, 0 forks; repository push recorded 2026-12-21. |
| Sanctions & PEP Screening | [com-macaroonnetwork-sanctions-pep-screening-v1](https://serverdex.io/server/com-macaroonnetwork-sanctions-pep-screening-v1) | `verified=false`, `owner=null` | Registry sourced, stdio; no remote health check exposed. | 0 GitHub stars, 0 forks; repository push recorded 2026-12-21. |
| Live UK Company Search | [com-macaroonnetwork-companies-house-live-search-v1](https://serverdex.io/server/com-macaroonnetwork-companies-house-live-search-v1) | `verified=false`, `owner=null` | Registry sourced, stdio; no remote health check exposed. | 0 GitHub stars, 0 forks; repository push recorded 2026-12-21. |

The API returns listing URLs for all five names, so the records already exist.
Claim these canonical records instead of submitting replacement entries.
`verified=false` and `owner=null` indicate that public ownership verification
is not recorded; they do not establish whether a sign-in claim is pending.

## Free ownership path

Serverdex's [terms](https://serverdex.io/terms) allow one account per person
and require a free listing to link to Serverdex from the server's own homepage
or repository. Its [ownership guide](https://serverdex.io/verified-mcp-servers)
describes claiming an existing listing and proving control through the
repository-owning GitHub account, a homepage token, or a DNS TXT record. Its
[pricing page](https://serverdex.io/pricing) says plans apply per listing.
The public terms do not publish a cap on distinct listings claimed by one
account, so account capacity for all five is not explicitly guaranteed by the
published policy.

The existing followed link at
[macaroonnetwork.com/bible-api](https://macaroonnetwork.com/bible-api) is
relevant to the Bible Evidence listing. The terms do not state that this one
product-page link automatically satisfies all five records. Before claiming
the four other listings on the existing account, each should have a followed
Serverdex link on its own service page or repository, or a Serverdex account
claim flow should confirm that the same owned parent homepage is acceptable.
No duplicate registration is needed for any of the five.

## Free distribution surfaces investigated

| Surface | Current evidence | Next action |
|---|---|---|
| Official MCP Registry | All five canonical records resolve: [Macaroon Network](https://registry.modelcontextprotocol.io/v0.1/servers/com.macaroonnetwork%2Fmcp-server/versions/latest), [Bible Evidence](https://registry.modelcontextprotocol.io/v0.1/servers/com.macaroonnetwork%2Fbible-evidence/versions/latest), [UK Logistics](https://registry.modelcontextprotocol.io/v0.1/servers/com.macaroonnetwork%2Fuk-logistics-operator-risk-check-v1/versions/latest), [Sanctions & PEP](https://registry.modelcontextprotocol.io/v0.1/servers/com.macaroonnetwork%2Fsanctions-pep-screening-v1/versions/latest), and [Live UK Company Search](https://registry.modelcontextprotocol.io/v0.1/servers/com.macaroonnetwork%2Fcompanies-house-live-search-v1/versions/latest). | Keep existing names and metadata current; no duplicate publish. |
| Glama | Existing [Macaroon Network MCP](https://glama.ai/mcp/servers/kevmoz/macaroonnetwork-mcp) and [Bible Evidence](https://glama.ai/mcp/servers/kevmoz/macaroon-bible-evidence-mcp) listings. | Maintain existing records; do not submit duplicates. |
| MCPServers.org | Existing [Bible Evidence](https://mcpservers.org/servers/macaroonnetwork-com-bible-api) record, showing the hosted endpoint and 11 tools. Exact public search found no additional Macaroon Network service records. | Keep Bible listing canonical. Other services share the already-listed MCP repository; assess separate submissions only if the directory supports distinct official registry names and no duplicate is returned by its own search. Free review is listed as up to two weeks; skip premium. |
| Serverdex | Five existing records above; all ownership fields are currently false/null. | Claim existing records after following each account's free ownership flow; keep listings canonical. |
| [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | Existing entries already link the Macaroon Network MCP and Bible Evidence repositories. | Maintain source metadata; no duplicate PR. |
| [Smithery](https://www.smithery.ai/future) | Official notice confirms the curated public registry remains, while account, CLI, API, and proxy services ended October 31, 2026. No publisher submission path is documented. | No submission route verified. |
| [MCP.so](https://mcp.so) | Public directory checked; available publisher promotion is paid, with no verified free submission route for these hosted servers. | Skipped to preserve the zero-spend constraint. |

No additional directory submission was made during this pass. The MCPServers.org
form is free but requires contact email and a manual category selection; its
existing Bible listing and shared-repository records must be treated as
duplicates unless the intake explicitly recognizes the distinct official
registry names. Do not treat GitHub stars, directory scores, listing age, or
registry presence as user adoption. Serverdex view/click counts require the
publisher account and are unavailable in the public API; no referral, install,
or conversion counts were exposed in public evidence.

## Website implementation checkpoint

An isolated website candidate adds followed Serverdex links to the homepage,
Bible Evidence page, and each of the three product pages. It also permanently
redirects `/shopify` to the source-established canonical `/agent-readiness`
route. The candidate built successfully and its local runtime returned 308 for
`/shopify`, 200 for `/agent-readiness`, and 200 for `/bible-api`. It has not
been deployed. Production changes remain coordinated with Window 3.

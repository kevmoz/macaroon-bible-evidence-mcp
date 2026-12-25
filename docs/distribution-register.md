# Commercial distribution register

Snapshot recorded 2026-12-25 from the [public Serverdex v1 API](https://serverdex.io/api/v1/servers)
and live endpoint checks. This tracks public evidence and observed adoption
signals; no claim or listing submission was made as part of this snapshot.

## Existing Serverdex records

| Service | Existing listing | Ownership field | Latest public live check | Adoption signals |
|---|---|---|---|---|
| Macaroon Network | [com-macaroonnetwork-mcp-server](https://serverdex.io/server/com-macaroonnetwork-mcp-server) | `verified=false`, `owner=null` | No remote health check; registry entry is stdio. | 0 GitHub stars, 0 forks; repository push observed 2026-12-21. |
| Bible Evidence | [com-macaroonnetwork-bible-evidence](https://serverdex.io/server/com-macaroonnetwork-bible-evidence) | `verified=false`, `owner=null` | Serverdex: `working`, 260 ms, protocol `2025-06-18`, 11 tools, checked 2026-12-24. Independent initialize/tools/list check on 2026-12-25 negotiated both `2025-06-18` and `2025-11-25`, with 11 tools. | 0 GitHub stars, 0 forks; Serverdex had recorded repository push 2026-11-24 at snapshot time. |
| UK Logistics Operator Risk Check | [com-macaroonnetwork-uk-logistics-operator-risk-check-v1](https://serverdex.io/server/com-macaroonnetwork-uk-logistics-operator-risk-check-v1) | `verified=false`, `owner=null` | No remote health check; registry entry is stdio. | 0 GitHub stars, 0 forks; repository push observed 2026-12-21. |
| Sanctions & PEP Screening | [com-macaroonnetwork-sanctions-pep-screening-v1](https://serverdex.io/server/com-macaroonnetwork-sanctions-pep-screening-v1) | `verified=false`, `owner=null` | No remote health check; registry entry is stdio. | 0 GitHub stars, 0 forks; repository push observed 2026-12-21. |
| Live UK Company Search | [com-macaroonnetwork-companies-house-live-search-v1](https://serverdex.io/server/com-macaroonnetwork-companies-house-live-search-v1) | `verified=false`, `owner=null` | No remote health check; registry entry is stdio. | 0 GitHub stars, 0 forks; repository push observed 2026-12-21. |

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
| Official MCP Registry | Bible Evidence `server.json` names `com.macaroonnetwork/bible-evidence`; Serverdex also shows the four other existing service records as registry sourced. | Keep manifests and package/remote metadata accurate; no duplicate listing. |
| Glama | Existing Bible Evidence listing and README score badge. | Maintain source mirror and link. |
| Serverdex | Five existing records above; all ownership fields are currently false/null. | Claim existing records after following each account's free ownership flow; keep listings canonical. |
| [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | Candidate community GitHub list. | Review current [contribution rules](https://github.com/punkpeye/awesome-mcp-servers/blob/main/CONTRIBUTING.md) and existing entries before preparing one factual entry. |
| [mcpservers.org](https://mcpservers.org/submit) | Its submit page currently offers a free listing with review within two weeks; paid priority is optional. | Check for existing imports before submitting any service. |
| [Smithery](https://www.smithery.ai/future) | Its official notice says the public registry remains curated; account, CLI, API, and proxy services ended on October 31, 2026. The notice does not document a new publisher submission path. | Recheck for a current official submission route before investing in a submission. |

No submission to an additional directory was made during this maintenance pass.
Do not treat GitHub stars, directory scores, or listing age as user adoption.
Serverdex view/click counts require the publisher account and are unavailable
in the public API snapshot; no user/install counts were exposed there.

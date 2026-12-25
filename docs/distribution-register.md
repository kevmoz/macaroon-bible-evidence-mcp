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

## Existing listing claim entry points

These are the existing canonical Serverdex pages. Open each page and use its
claim flow to take over the existing entry; do not use the submit form or make
a replacement record.

| Listing | Existing Serverdex claim entry | Owned site page with the intended followed backlink | Public backlink state |
|---|---|---|---|
| Macaroon Network | [Open existing listing](https://serverdex.io/server/com-macaroonnetwork-mcp-server) | [Homepage](https://macaroonnetwork.com/) | Live in public HTML as one followed anchor; page returns HTTP 200. |
| Bible Evidence | [Open existing listing](https://serverdex.io/server/com-macaroonnetwork-bible-evidence) | [Bible API page](https://macaroonnetwork.com/bible-api) | Live and followed; page returns HTTP 200. |
| UK Logistics Operator Risk Check | [Open existing listing](https://serverdex.io/server/com-macaroonnetwork-uk-logistics-operator-risk-check-v1) | [Product page](https://macaroonnetwork.com/listings/uk-logistics-operator-risk-check-v1) | Live in public HTML as one followed anchor; page returns HTTP 200. |
| Sanctions & PEP Screening | [Open existing listing](https://serverdex.io/server/com-macaroonnetwork-sanctions-pep-screening-v1) | [Product page](https://macaroonnetwork.com/listings/sanctions-pep-screening-v1) | Live in public HTML as one followed anchor; page returns HTTP 200. |
| Live UK Company Search | [Open existing listing](https://serverdex.io/server/com-macaroonnetwork-companies-house-live-search-v1) | [Product page](https://macaroonnetwork.com/listings/companies-house-live-search-v1) | Live in public HTML as one followed anchor; page returns HTTP 200. |

The detail page itself is the claim entry URL; a separate public claim URL is
not exposed before signing in. A founder must sign into the existing Serverdex
account, open each canonical page, and choose the free claim flow. The
Serverdex guide allows one of: GitHub ownership, a homepage meta token, or a
DNS TXT token. Tokens are generated inside the authenticated claim flow and
must not be guessed. If choosing the homepage method, the verification page is
`https://macaroonnetwork.com/`; the tag name is
`serverdex-site-verification`. If choosing DNS, publish the token as a TXT
value on `macaroonnetwork.com`. The GitHub path needs the account that owns
`kevmoz` and its repositories. The free-link requirement and supported proof
methods are documented in the [Serverdex ownership guide](https://serverdex.io/verified-mcp-servers)
and [terms](https://serverdex.io/terms). No owner account was accessed during
this pass, so no claim token or pending-claim state is known.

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
route. Candidate CI passed and the PR merged to `main` as
`ecb5cf241fb9c917709527e44af3120543c2787a`. A production-base review worktree
confirmed the patch applies only to the four accepted paths. A foreground
production build was attempted on the existing production branch
`crypto-marketplace-landing-page-2026-12-20` at `0981c3a4c07c2c029b95c11ab239868ad948237a`,
but TypeScript failed in unrelated existing `app/crypto` files: missing
`approval_status`/`payment` type properties, a missing React import, and an
implicit-any error. Those files were not changed. No service restart occurred.

The exact pre-release `.next` tree (build ID `IudlVr9iNdmu74Ntj6T9h`) and source
files are backed up at
`/opt/macaroonnetwork/.deployment-backups/serverdex-production-20261225T134848Z`.
The failed build tree was also retained there, the accepted patch was reversed,
and the original build was restored. The website service stayed active with
PID `1983713`. Post-rollback public checks returned 200 for `/`, `/services`,
`/developers`, `/bible-api`, `/agent-readiness`, `/agent-readiness/methodology`,
all three product pages, `robots.txt`, `sitemap.xml`, and the Shopify scanner
health endpoint. `/shopify` remains 404. The existing Bible Evidence Serverdex
link remains present in public HTML. No successful production deployment has
occurred; the four new backlinks and `/shopify` redirect remain pending until
the unrelated production-branch type errors are resolved and accepted.

No real referral, install or conversion count was exposed in public evidence.
The Bible service-catalogue CTA remains in the merged candidate but is not live
or separately attributed. Production changes remain coordinated with Window 3.

### Build recovery candidate — 2026-12-25

The existing TypeScript blocker is now repaired in isolated commit
`e6d4bb4aab736ec2e29f5fb9c11d1d9453588db3` on branch
`codex/serverdex-build-recovery-0981-20261225`, based on the exact production
HEAD `0981c3a4c07c2c029b95c11ab239868ad948237a`. The commit contains the four
merged PR #171 website files and four narrowly scoped production build fixes:
the directory's public payment type now declares the API's `amount_atomic`
and optional L402 facts; crypto cards and detail pages use the existing
`Available`/`Approved`/`Pending` status badge contract; `useEffect` is imported;
and the status color lookup is fully typed.

An independent reviewer passed with no blockers. Reviewer checked 139 live
public service records and confirmed the `payment` object and integer
`amount_atomic` fields. Local gates passed: `npm run build` (including
TypeScript), scoped ESLint, and `npm run test:unit` (89/89). Local runtime
verified `/shopify` 308 to `/agent-readiness` (200), plus the exact Serverdex
links on the homepage, Bible page, UK Logistics, and Sanctions pages. The
Live UK Company Search route timed out during one local HTML request and is
not counted as runtime-verified here.

Production remains unchanged. A read-only recheck still found production at
`crypto-marketplace-landing-page-2026-12-20` / `0981c3a4`, active service PID
`1983713`, and fallback build ID `IudlVr9iNdmu74Ntj6T9h`; existing dirty
registry files remain untouched. The candidate has not been deployed. Window 3
coordination confirmation is pending, including its accepted P7 hash and
production rollout sequence. Preserve the existing fallback and freshen the
backup immediately before deployment. Required release verification remains
five exact public HTML backlinks, `/shopify`, commercial route, existing site
pages, Shopify scanner health, and accepted v455/Caddy/SealKeeper behavior.

### Public pre-deployment regression snapshot — 2026-12-25 14:28 UTC

A read-only external check after the build-recovery candidate passed found HTTP
200 for the homepage, `/services`, `/developers`, `/bible-api`,
`/agent-readiness`, `/agent-readiness/methodology`, all three relevant product
pages, `robots.txt`, `sitemap.xml`, `shopify.macaroonnetwork.com/healthz`, and
`api.macaroonnetwork.com/api/public/services`. The fallback remains live:
`/shopify` returns 404. Exact HTML anchor checks found the Bible Evidence link
present and all four additional candidate backlinks absent. This is the
current pre-deployment baseline, not release verification.

### Runtime verification follow-up — 2026-12-25 14:30 UTC

The Live UK Company Search local HTML request was rerun against the exact
built candidate with `REGISTRY_FETCH_TIMEOUT_MS=6000`; it returned HTTP 200,
the expected page title, and the exact Serverdex href
`https://serverdex.io/server/com-macaroonnetwork-companies-house-live-search-v1`.
All five candidate backlinks are now verified in local runtime HTML. The live
production pre-deployment baseline remains unchanged: only the Bible Evidence
backlink is present there until deployment.

### Public production deployment — 2026-12-25 15:11 UTC

The actual Caddy public upstream was identified as `localhost:3001`, served by
`/opt/staging/macaroonnetwork-staging` at baseline `4657db190173d1af2f63ebf45e0aa0e4e97f7cb8`.
The accepted website-only changes were independently reviewed and ported to
that exact upstream as commit
`1e9bb7a6a36b64b8126fc86020b9750a2194cca3` (parent `4657db19`) on branch
`codex/serverdex-public-upstream-4657-20261225`. The live Next process is PID
`2013845` on port 3001, BUILD_ID `_Ego9HFKt5b-Bo6kvEfHJ`. Caddy remains active
on the existing route to `localhost:3001`; its Caddyfile hash remains
`bf4e52bb98ade31ef9bb6fe9578efb844d748af2f7ca678c577aa9733a714eb1` and
`caddy validate` passed. No Caddy change was made.

Public verification returned HTTP 200 and exactly one rendered `<a>` for each
existing Serverdex listing on the homepage, Bible page, UK Logistics, Sanctions
& PEP, and Live UK Company Search. `/shopify` returns 308 to `/agent-readiness`,
which returns 200. The Bible `/services` commercial CTA is present. `/services`,
`/developers`, `/agent-readiness`, `/agent-readiness/methodology`, `/crypto`,
`/listings`, `robots.txt`, `sitemap.xml`, and `shopify.macaroonnetwork.com/healthz`
all returned 200. The public services API returned 200. A no-payment x402
request still returns 402 with `PAYMENT-REQUIRED`.

The separate `/opt/macaroonnetwork` directory service has been restored to its
pre-release source and build, PID `2013616`, BUILD_ID
`IudlVr9iNdmu74Ntj6T9h`; unrelated registry edits remain untouched. The
original Caddy-upstream checkout at `4657db19` remains intact with its dirty
Bible backlink, package-lock, and staging log preserved. The verified rollback
archive, build logs, public verification log, state files, and SHA-256 manifest
are at
`/opt/macaroonnetwork/.deployment-backups/serverdex-public-upstream-20261225T1450Z`.
Window 3 was informed that P7 must preserve/adopt production website commit
`1e9bb7a6` before its later rollout.
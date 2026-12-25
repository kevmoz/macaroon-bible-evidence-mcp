# Connect to Macaroon Bible Evidence

The hosted service uses Streamable HTTP and needs no API key:

`https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/`

The server is read-only. Client installation and configuration can change by
client version; the upstream guides below are the source of truth for editor UI.

## Cursor

Open Cursor Settings and add an MCP server, or add this server to the user
configuration file `~/.cursor/mcp.json` (workspace configuration is
`.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "macaroon-bible-evidence": {
      "url": "https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/"
    }
  }
}
```

Restart or reload MCP servers in Cursor, then check that the 11
`faith_*` tools appear.

- [Cursor MCP setup guide](https://cursor.com/guides/coding-agent-mcp)
- [Cursor MCP configuration reference](https://docs.cursor.com/context/mcp)

## Visual Studio Code

In VS Code, open the Command Palette and choose **MCP: Add Server**. Select
HTTP, enter the endpoint above, and save it in the workspace or user profile.
For a workspace, the equivalent `.vscode/mcp.json` configuration is:

```json
{
  "servers": {
    "macaroon-bible-evidence": {
      "type": "http",
      "url": "https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/"
    }
  }
}
```

Start the server from the MCP view and approve its tools when VS Code prompts.

- [VS Code MCP setup guide](https://code.visualstudio.com/docs/agent-customization/mcp-servers)

## Claude Code

Add the remote HTTP server at user scope:

```bash
claude mcp add --transport http macaroon-bible-evidence https://api.macaroonnetwork.com/mcp-faith-evidence-v1/mcp/
```

Check its status with `claude mcp list`, or inspect tools in Claude Code with
`/mcp`. Project scope is also available if you prefer to keep configuration
with a project.

- [Claude Code MCP setup guide](https://code.claude.com/docs/en/mcp)

## Other clients

For a client that accepts a remote Streamable HTTP MCP server, use the endpoint
shown above and leave authentication headers unset. If the client only supports
local stdio, use the package installation steps in the [README](../README.md).

## Listing links

- [Serverdex report and ownership](https://serverdex.io/server/com-macaroonnetwork-bible-evidence)
- [Official MCP Registry entry](https://registry.modelcontextprotocol.io/?search=com.macaroonnetwork%2Fbible-evidence)
- [Macaroon Network service page](https://macaroonnetwork.com/bible-api)

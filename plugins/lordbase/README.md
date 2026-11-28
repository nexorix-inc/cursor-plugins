# LordBase for Cursor

Managed PostgreSQL, Redis and MongoDB: inspect databases, run queries, monitor health and manage backups.

This first-party plugin connects Cursor directly to the hosted LordBase MCP server:
`https://api.lordbase.com/e/v1/mcp/`. An existing LordBase account with the required resource access is needed.
Account quotas and roles apply.

## Connect

Install this plugin from the marketplace once it has been approved. For local testing,
copy this plugin directory into `~/.cursor/plugins/local/lordbase/` and restart Cursor.
Alternatively add the following to your Cursor MCP configuration:

```json
{
  "mcpServers": {
    "lordbase": {
      "url": "https://api.lordbase.com/e/v1/mcp/"
    }
  }
}
```

Select Connect/Authenticate in Cursor. Sign in to LordBase, review the callback
address and approve read-only or management access. OAuth discovery and dynamic
public-client registration use S256 PKCE; no shared client secret is bundled.
Cursor documents `http://localhost:8787/callback` for desktop and
`https://www.cursor.com/agents/mcp/oauth/callback` for web agents.
Access is revocable in the product dashboard. If an expiring token has no refresh
token, authenticate again when it expires. Never commit account credentials or
access tokens.

## Example prompts

- List my workspaces and their databases.
- Show the tables in my demo PostgreSQL database.
- Show database health and recent metrics.

## Effects and access

Query execution, backup restores and pausing databases can change data or availability. Request read-only access unless writes are needed. Connection passwords are excluded from tool results.

Ask the user to confirm changes before invoking a write tool. Start by listing
resources and use returned IDs; never invent workspace, store or database IDs.

## Documentation and support

- Product: https://lordbase.com
- Documentation: https://lordbase.com/docs/integration/ai-assistants/
- Privacy: https://lordbase.com/en/privacy-policy/
- Support: support@nexorix.com

## License

Plugin configuration and documentation are MIT licensed. Product services,
trademarks and logos remain the property of their respective owners.

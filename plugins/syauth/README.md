# SyAuth for Cursor

Manage SyAuth workspaces, OAuth applications, users and groups; inspect statistics and audit events.

This first-party plugin connects Cursor directly to the hosted SyAuth MCP server:
`https://api.syauth.com/e/v1/assistant/mcp`. An existing SyAuth account with the required resource access is needed.
Account quotas and roles apply.

## Connect

Install this plugin from the marketplace once it has been approved. For local testing,
copy this plugin directory into `~/.cursor/plugins/local/syauth/` and restart Cursor.
Alternatively add the following to your Cursor MCP configuration:

```json
{
  "mcpServers": {
    "syauth": {
      "url": "https://api.syauth.com/e/v1/assistant/mcp"
    }
  }
}
```

Select Connect/Authenticate in Cursor. Sign in to SyAuth, review the callback
address and approve read-only or management access. OAuth discovery and dynamic
public-client registration use S256 PKCE; no shared client secret is bundled.
Cursor documents `http://localhost:8787/callback` for desktop and
`https://www.cursor.com/agents/mcp/oauth/callback` for web agents.
Access is revocable in the product dashboard. If an expiring token has no refresh
token, authenticate again when it expires. Never commit account credentials or
access tokens.

## Example prompts

- List my workspaces.
- List the applications in my workspace.
- Show the Demo Readers group and its members.

## Effects and access

User creation can send verification emails. User and group operations can use customer-controlled external database storage. Deactivation and membership changes affect application access. Password input and application secret output are excluded.

Ask the user to confirm changes before invoking a write tool. Start by listing
resources and use returned IDs; never invent workspace, store or database IDs.

## Documentation and support

- Product: https://syauth.com
- Documentation: https://syauth.com/docs/integration/ai-assistants/
- Privacy: https://syauth.com/en/privacy-policy
- Support: support@nexorix.com

## License

Plugin configuration and documentation are MIT licensed. Product services,
trademarks and logos remain the property of their respective owners.

# Nexrayon for Cursor

Manage Nexrayon store products, inventory, cash-on-delivery orders and shipment tracking.

This first-party plugin connects Cursor directly to the hosted Nexrayon MCP server:
`https://api.nexrayon.com/mcp`. An existing Nexrayon account with the required resource access is needed.
Account quotas and roles apply.

## Connect

Install this plugin from the marketplace once it has been approved. For local testing,
copy this plugin directory into `~/.cursor/plugins/local/nexrayon/` and restart Cursor.
Alternatively add the following to your Cursor MCP configuration:

```json
{
  "mcpServers": {
    "nexrayon": {
      "url": "https://api.nexrayon.com/mcp"
    }
  }
}
```

Select Connect/Authenticate in Cursor. Sign in to Nexrayon, review the callback
address and approve read-only or management access. OAuth discovery and dynamic
public-client registration use S256 PKCE; no shared client secret is bundled.
Cursor documents `http://localhost:8787/callback` for desktop and
`https://www.cursor.com/agents/mcp/oauth/callback` for web agents.
Access is revocable in the product dashboard. If an expiring token has no refresh
token, authenticate again when it expires. Never commit account credentials or
access tokens.

## Example prompts

- Show my connected store.
- List products and inventory for my store.
- Summarize recent orders and sales.

## Effects and access

Product, price, inventory and order changes affect store operations and may send merchant-configured webhooks. Shipping may contact a configured carrier. Order data may include shopper contact and delivery details; connect only if you are authorized to share them.

Ask the user to confirm changes before invoking a write tool. Start by listing
resources and use returned IDs; never invent workspace, store or database IDs.

## Documentation and support

- Product: https://nexrayon.com
- Documentation: https://nexrayon.com/fr/support
- Privacy: https://nexrayon.com/fr/confidentialite
- Support: support@nexorix.com

## License

Plugin configuration and documentation are MIT licensed. Product services,
trademarks and logos remain the property of their respective owners.

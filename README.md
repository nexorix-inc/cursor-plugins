# Nexorix plugins for Cursor

Three first-party remote MCP plugins, maintained by Nexorix:

| Plugin | Purpose | Endpoint |
|---|---|---|
| [LordBase](plugins/lordbase/README.md) | Managed databases, backups and PostgreSQL Data API | https://api.lordbase.com/e/v1/mcp/ |
| [SyAuth](plugins/syauth/README.md) | Application authentication and identity management | https://api.syauth.com/e/v1/assistant/mcp |
| [Nexrayon](plugins/nexrayon/README.md) | Products, inventory, orders and shipments | https://api.nexrayon.com/mcp |

Each plugin has its own manifest, MCP configuration, logo and setup instructions.
The root `.cursor-plugin/marketplace.json` describes the multi-plugin repository.
The repository contains configuration and public documentation only. The hosted
services are deployed independently.

## Development

Copy a plugin directory to `~/.cursor/plugins/local/<plugin-name>/` and restart
Cursor. Each plugin initiates OAuth through the server's metadata. See its README
for access choices, examples and side effects. Run `python3 scripts/validate.py`
to validate file structure, names, endpoints, logos and absence of bundled secrets.

## Submission

Target public repository: https://github.com/nexorix-inc/cursor-plugins.
Publish this directory under that company account,
then submit its URL at https://cursor.com/marketplace/publish. Marketplace review
and approval are controlled by Cursor; this local package is not a published listing.
See https://cursor.com/docs/reference/plugins for the current format.

## Support and licensing

Support: support@nexorix.com. Configuration and documentation: MIT; logos and
product marks retain their owners' rights.

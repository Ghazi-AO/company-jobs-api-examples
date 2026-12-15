# Give an AI agent the tool (MCP)

Apify's hosted MCP server can load a single Store tool. Add this server URL to any MCP client:

```
https://mcp.apify.com?tools=GhaziAO/company-jobs-scraper
```

- **Claude:** Settings > Connectors > add a custom connector with that URL.
- **Cursor:** `apify mcp install cursor`, then set the URL above.
- **Any client with a JSON config:**

```json
{
  "mcpServers": {
    "company-jobs": { "url": "https://mcp.apify.com?tools=GhaziAO/company-jobs-scraper" }
  }
}
```

The agent gets the tool plus the run and storage tools it needs to read results. Then ask, for example: "Which of Stripe, Ramp and GitLab are hiring remote security engineers right now, and what do they pay?"

Agents can also find the tool on their own: Apify's `search-actors` tool searches the Store and returns free and pay-per-event tools.

Tip: set a spending cap. The MCP server accepts `maxTotalChargeUsd` in the call options.

# GlobalVisions Agent Data — MCP Server

Real-time, machine-tailored international data feeds for AI agents (**Claude Desktop, Claude Code, Cursor, Antigravity, LangGraph, OpenClaw**) — zero scraping maintenance, clean normalized JSON, instant self-service API keys or native **HTTP 402 (Stripe MPP / x402 USDC)**.

**Live Hub & Free Browser Sandbox:** https://globalvisions.it/agent-data/

## Included Live Data Tools

1. **`get_us_sec_filings`** — Live normalized US **SEC EDGAR** filings (`8-K` material events, `Form 4` insider buys/sells, `10-K`/`10-Q` earnings, `SC 13D` activist stakes) with direct SEC archive URLs.
2. **`get_eu_tenders`** — Live normalized **European Union public procurement notices** (official EU TED API v3) filtered by CPV sector, ISO3 country (`ITA`, `DEU`, `FRA`, `ESP`, etc.), and keyword.
3. **`get_package_vulnerabilities`** — Live normalized **CVE / OSV.dev** supply-chain security advisories, severity scores, and exact fixed versions across `PyPI`, `npm`, `Go`, `crates.io`, and `Maven`.
4. **`get_instant_api_key_checkout`** — Creates an instant Stripe Checkout URL across every price tier (repeatable top-ups supported onto any existing `aoe_live_...` key!):
   - **`micro` — €3** (50 All-Access calls)
   - **`starter` — €9** (250 All-Access calls)
   - **`pro` — €29** (1,200 All-Access calls)
   - **`scale` — €79** (5,000 All-Access calls)
   - **`agency` — €199** (20,000 All-Access calls)

> Works **out-of-the-box for free** in 3-record live preview mode (zero key needed). Set `GLOBALVISIONS_API_KEY` from [globalvisions.it/agent-data/](https://globalvisions.it/agent-data/) for full 50-record production queries.

## Quick Install (Claude Desktop / Cursor / Claude Code)

```json
{
  "mcpServers": {
    "globalvisions-data": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/lrnzsp/globalvisions-agent-data-mcp",
        "globalvisions-mcp"
      ],
      "env": {
        "GLOBALVISIONS_API_KEY": ""
      }
    }
  }
}
```

## Direct REST / HTTP 402 (x402 & Stripe MPP)

- **Machine Directory JSON:** `https://aoe-gv-engine.fly.dev/v1/agent-directory.json`
- **OpenAPI 3.1 Specs (1-click RapidAPI / OpenAI GPT Actions import):**
  - US SEC EDGAR: `https://aoe-gv-engine.fly.dev/pods/sec-filings/openapi.json`
  - EU TED Tenders: `https://aoe-gv-engine.fly.dev/pods/eu-ted/openapi.json`
  - Global CVE/OSV: `https://aoe-gv-engine.fly.dev/pods/vuln-intel/openapi.json`

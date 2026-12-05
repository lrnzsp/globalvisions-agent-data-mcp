# GlobalVisions Agent Data — MCP Server (15 Live International Data Tools)

Real-time, machine-tailored international data feeds for AI agents (**Claude Desktop, Claude Code, Cursor, Antigravity, LangGraph, OpenClaw**) — zero scraping maintenance, clean normalized JSON, free 3-record live preview out-of-the-box, repeatable self-service API keys from **€3**, or native **HTTP 402 (Stripe MPP / x402 USDC)**.

- **Live Hub & Interactive Browser Sandbox:** https://globalvisions.it/agent-data/
- **Free AI Agent Readiness & `llms.txt` Auditor:** https://globalvisions.it/apps/agent-readiness/
- **Machine-Readable Directory JSON:** https://aoe-gv-engine.fly.dev/v1/agent-directory.json

---

## Included Live MCP Tools (15 Tools · 10 International Feeds)

| # | Tool | Official Live Source | Use Case |
| :- | :--- | :--- | :--- |
| 1 | `get_us_sec_filings` | US SEC EDGAR EFTS | `8-K` material events, `Form 4` insider buys/sells, `10-K/10-Q`, `SC 13D` |
| 2 | `get_prediction_market_signals` | Polymarket Gamma API | YES+NO probability-sum divergence (bps), 24h volume velocity & liquidity anomalies |
| 3 | `get_defi_yields` | DeFiLlama Yields API | Risk-adjusted DeFi yield pools (organic vs incentive APY, IL risk, TVL depth) |
| 4 | `get_defi_hacks` | DeFiLlama Hacks API | Normalized multi-chain protocol exploit & bridge hack alerts |
| 5 | `get_ecb_fx_rates` | European Central Bank (Frankfurter v1) | Official central bank FX reference rates + 30-day momentum in bps |
| 6 | `get_us_treasury_yields` | US Treasury Fiscal Data | Official Treasury Bills, Notes, Bonds, TIPS & FRN interest rate curve |
| 7 | `get_worldbank_macro` | World Bank Indicators v2 | Sovereign CPI inflation, real GDP growth, unemployment & debt/GDP by ISO3 |
| 8 | `get_us_federal_regulations` | US Federal Register API | Live federal rules, proposed rules, executive orders & SEC/FDA/EPA/FCC notices |
| 9 | `get_clinical_trials` | NIH ClinicalTrials.gov v2 | Phase 2/3 biotech trials, sponsors, enrollment & completion catalyst dates |
| 10 | `get_fda_recalls` | US openFDA Enforcement API | Drug, food & medical device recalls, risk class & distribution patterns |
| 11 | `get_eu_tenders` | EU TED API v3 | European Union public procurement notices by CPV sector, ISO3 country & keyword |
| 12 | `get_seismic_catastrophe_triggers` | USGS Earthquake GeoJSON | Geofenced seismic events with parametric insurance severity tiers & tsunami flags |
| 13 | `get_global_natural_hazards` | NASA EONET v3 | Active global cyclones, wildfires, volcanoes & floods with GPS coordinates |
| 14 | `get_package_vulnerabilities` | Google OSV.dev API | Normalized CVEs, severity scores & fixed versions across PyPI, npm, Go, crates, Maven |
| 15 | `get_instant_api_key_checkout` | Stripe Checkout Live | Instant repeatable All-Access packs (`micro` €3 / 50 calls → `agency` €199 / 20,000 calls) |

> Works **out-of-the-box for free** in 3-record live preview mode (zero API key required). Set `GLOBALVISIONS_API_KEY` from [globalvisions.it/agent-data/](https://globalvisions.it/agent-data/) for full 50-record production queries across all 10 feeds.

---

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

## Direct REST, OpenAPI 3.0 & HTTP 402 (x402 / Stripe MPP)

Every feed also exposes an OpenAPI 3.0.3 schema for direct REST, RapidAPI, or OpenAI GPT Actions integration — discover all 10 live OpenAPI URLs via `GET https://aoe-gv-engine.fly.dev/v1/agent-directory.json` or `https://aoe-gv-engine.fly.dev/llms.txt`.

## License

MIT — Built by [Global Visions OÜ](https://globalvisions.it).

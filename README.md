# GlobalVisions Agent Data — MCP Server (16 Live International Data & Compliance Tools)

[![GlobalVisions MCP Server](https://glama.ai/mcp/servers/lrnzsp/globalvisions-agent-data-mcp/badges/score.svg)](https://glama.ai/mcp/servers/lrnzsp/globalvisions-agent-data-mcp)

Real-time, machine-tailored international data & EU compliance feeds for AI agents (**Claude Desktop, Claude Code, Cursor, Antigravity, LangGraph, OpenClaw**) — zero scraping maintenance, clean normalized JSON, free 3-record live preview out-of-the-box, repeatable self-service All-Access API keys from **€0.99 (15 calls)**, or native **HTTP 402 (Stripe MPP / x402 USDC)**.

- **Live Hub & Interactive Browser Sandbox:** https://globalvisions.it/agent-data/
- **Free AI Agent Readiness & `llms.txt` Auditor (€0.99 SVG Badge / €5 Fix Pack):** https://globalvisions.it/apps/agent-readiness/
- **Free EU AI Act Risk Classifier (€0.99 Trust Seal / €9 Compliance Pack):** https://globalvisions.it/apps/eu-ai-act-checker/
- **Free EU CRA SBOM & OSV CVE Auditor (€0.99 Audited Badge / €5 CycloneDX 1.5 Pack):** https://globalvisions.it/apps/sbom-cve-auditor/
- **12 Engineering & Compliance Guides (EN & IT):** https://globalvisions.it/guides/
- **Machine-Readable Directory JSON:** https://aoe-gv-engine.fly.dev/v1/agent-directory.json

---

## Included Live MCP Tools (16 Tools · 10 International Feeds + EU AI Act)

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
| 15 | `get_instant_api_key_checkout` | Stripe Checkout Live | Instant repeatable All-Access packs (`nano` €0.99 / 15 calls → `agency` €199 / 20,000 calls) |
| 16 | `check_eu_ai_act_compliance` | Regulation (EU) 2024/1689 Engine | Instant EU AI Act risk-tier classification (Art. 5, Annex III, Art. 50, Art. 4) |

> Works **out-of-the-box for free** in 3-record live preview mode (zero API key required). Set `GLOBALVISIONS_API_KEY` from [globalvisions.it/agent-data/](https://globalvisions.it/agent-data/) (starting at **€0.99**) for full production queries across all 10 feeds.

---

## Run Hosted on Apify Store (Pay-Per-Event · Zero Checkout Friction)

Prefer instant cloud runs billed per event on your existing Apify account? All 5 hosted Actors are live at **[apify.com/lrnz](https://apify.com/lrnz)**:

| Hosted Apify Actor | Pricing | Direct Link |
| :--- | :--- | :--- |
| **EU TED Tenders Intelligence** | `$0.01 / event` | https://apify.com/lrnz/aoe-eu-ted-tenders-intelligence |
| **Polymarket Mispricing Scanner** | `$0.01 / event` | https://apify.com/lrnz/globalvisions-polymarket-mispricing-scanner |
| **AI Agent Readiness & GEO Auditor** | `$0.05 / event` | https://apify.com/lrnz/ai-agent-readiness-geo-auditor |
| **EU AI Act Article 50 Classifier** | `$0.05 / event` | https://apify.com/lrnz/eu-ai-act-article-50-classifier |
| **EU CRA SBOM & CVE Auditor** | `$0.05 / event` | https://apify.com/lrnz/eu-cra-sbom-cve-auditor |

---

## Companion Ecosystem Integrations
- **n8n Community Node (8 operations):** https://github.com/lrnzsp/n8n-nodes-globalvisions-agent-data
- **GitHub Action (GEO & EU CRA CI):** https://github.com/lrnzsp/globalvisions-compliance-action
- **Zero-Dependency Python CLI & SDK (`gv-data`):** https://github.com/lrnzsp/globalvisions-data-cli
- **Build Your Own Paid MCP Server (€9 Starter Kit):** https://globalvisions.it/kits/mcp-monetization-kit/
- **Hosted Pay-Per-Event Apify Store Actors (5 Live):** https://apify.com/lrnz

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

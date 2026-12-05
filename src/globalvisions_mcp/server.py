"""MCP Server connecting AI agents to GlobalVisions real-time EU TED, US SEC EDGAR, and Global CVE/OSV APIs."""

from __future__ import annotations

import json
import os
from typing import Any

import httpx

try:
    from mcp.server.mcpserver import MCPServer as _MCPServer
except ImportError:
    from mcp.server.fastmcp import FastMCP as _MCPServer  # type: ignore[no-redef]

BASE_URL = os.environ.get("GLOBALVISIONS_API_BASE", "https://aoe-gv-engine.fly.dev").rstrip("/")
HUB_URL = "https://globalvisions.it/agent-data/"

mcp = _MCPServer(
    name="globalvisions-agent-data",
    instructions=(
        "Real-time structured international intelligence for AI agents: "
        "US SEC EDGAR corporate/insider filings (8-K, Form 4, 10-K/Q, SC 13D), "
        "EU TED public procurement tenders, and Global OSV/CVE supply-chain security advisories. "
        "Set GLOBALVISIONS_API_KEY (from https://globalvisions.it/agent-data/) for full 50-record queries; "
        "without a key, tools automatically return a free 3-record live preview."
    ),
)


def _headers() -> dict[str, str]:
    headers: dict[str, str] = {"Accept": "application/json"}
    api_key = os.environ.get("GLOBALVISIONS_API_KEY", "").strip()
    if api_key:
        headers["X-API-Key"] = api_key
    x_pay = os.environ.get("GLOBALVISIONS_X_PAYMENT", "").strip()
    if x_pay:
        headers["X-Payment"] = x_pay
    return headers


async def _query(paid_path: str, preview_path: str, params: dict[str, Any]) -> str:
    hdrs = _headers()
    has_auth = "X-API-Key" in hdrs or "X-Payment" in hdrs
    path = paid_path if has_auth else preview_path
    async with httpx.AsyncClient(timeout=25.0) as client:
        resp = await client.get(f"{BASE_URL}{path}", params=params, headers=hdrs)
        if resp.status_code == 402:
            return json.dumps(
                {
                    "status": 402,
                    "message": "API key missing/exhausted or payment required. Get an instant key (€29 single feed / €79 all-access) at https://globalvisions.it/agent-data/",
                    "payment_challenge": resp.json(),
                },
                indent=2,
            )
        resp.raise_for_status()
        data = resp.json()
        if not has_auth:
            data["upgrade_note"] = f"Showing free 3-record preview. Set GLOBALVISIONS_API_KEY from {HUB_URL} for up to 50 records/call."
        return json.dumps(data, indent=2)


@mcp.tool()
async def get_us_sec_filings(
    category: str = "material_events",
    keyword: str = "artificial intelligence",
    limit: int = 10,
) -> str:
    """Fetch live normalized US SEC EDGAR filings (material_events=8-K, insider_trading=Form 4, earnings_reports=10-K/Q, activist_ma=SC 13D/S-4)."""
    return await _query(
        "/pods/sec-filings/v1/filings",
        "/pods/sec-filings/v1/preview",
        {"category": category, "q": keyword, "limit": limit},
    )


@mcp.tool()
async def get_eu_tenders(
    sector: str = "it_software",
    country: str = "",
    keyword: str = "",
    limit: int = 10,
) -> str:
    """Fetch live normalized European Union public procurement notices from official EU TED v3 (sectors: it_software, business_consulting, engineering_energy, all; country ISO3 e.g. ITA, DEU, FRA)."""
    params: dict[str, Any] = {"sector": sector, "limit": limit}
    if country:
        params["country"] = country.upper()
    if keyword:
        params["q"] = keyword
    return await _query("/pods/eu-ted/v1/tenders", "/pods/eu-ted/v1/preview", params)


@mcp.tool()
async def get_package_vulnerabilities(
    ecosystem: str = "PyPI",
    package: str = "langchain",
    version: str = "",
    limit: int = 10,
) -> str:
    """Fetch live normalized CVEs, severity scores, and fixed versions from OSV.dev (ecosystems: PyPI, npm, Go, crates.io, Maven)."""
    params: dict[str, Any] = {"ecosystem": ecosystem, "package": package, "limit": limit}
    if version:
        params["version"] = version
    return await _query("/pods/vuln-intel/v1/advisories", "/pods/vuln-intel/v1/preview", params)


@mcp.tool()
async def get_prediction_market_signals(min_volume_24h: float = 5000.0, limit: int = 15) -> str:
    """Scan live Polymarket markets for YES+NO probability-sum divergence (bps), 24h volume velocity, and liquidity anomalies."""
    return await _query(
        "/pods/prediction-arb/v1/signals",
        "/pods/prediction-arb/v1/preview",
        {"min_volume_24h": min_volume_24h, "limit": limit},
    )


@mcp.tool()
async def get_clinical_trials(condition: str = "oncology", status: str = "RECRUITING", limit: int = 10) -> str:
    """Fetch live normalized NIH ClinicalTrials.gov v2 biotech studies with phase, sponsor, enrollment, and completion catalyst dates."""
    return await _query(
        "/pods/clinical-trials/v1/studies",
        "/pods/clinical-trials/v1/preview",
        {"condition": condition, "status": status, "limit": limit},
    )


@mcp.tool()
async def get_fda_recalls(domain: str = "drug", keyword: str = "", limit: int = 10) -> str:
    """Fetch live normalized US openFDA recalls & enforcement alerts (domain: drug, food, device)."""
    params: dict[str, Any] = {"domain": domain, "limit": limit}
    if keyword:
        params["q"] = keyword
    return await _query("/pods/fda-recalls/v1/recalls", "/pods/fda-recalls/v1/preview", params)


@mcp.tool()
async def get_defi_yields(
    chain: str = "",
    stablecoin_only: bool = True,
    min_tvl_usd: float = 1_000_000.0,
    limit: int = 15,
) -> str:
    """Fetch risk-adjusted live DeFi yield pools (organic vs incentive APY, IL risk, TVL depth) across Ethereum, Arbitrum, Base, Solana, etc."""
    params: dict[str, Any] = {
        "stablecoin_only": str(stablecoin_only).lower(),
        "min_tvl_usd": min_tvl_usd,
        "limit": limit,
    }
    if chain:
        params["chain"] = chain
    return await _query("/pods/defi-intel/v1/yields", "/pods/defi-intel/v1/preview", params)


@mcp.tool()
async def get_defi_hacks(chain: str = "", min_loss_usd: float = 0.0, limit: int = 15) -> str:
    """Fetch recent normalized DeFi protocol exploits, bridge hacks, and loss amounts for crypto security & risk-off agents."""
    params: dict[str, Any] = {"min_loss_usd": min_loss_usd, "limit": limit}
    if chain:
        params["chain"] = chain
    return await _query("/pods/defi-intel/v1/hacks", "/pods/defi-intel/v1/preview", params)


@mcp.tool()
async def get_us_federal_regulations(
    doc_type: str = "rule",
    keyword: str = "",
    agency: str = "",
    significant_only: bool = False,
    limit: int = 15,
) -> str:
    """Fetch live normalized US Federal Register rules, proposed rules, executive orders & agency notices (doc_type: rule, proposed_rule, executive_order, notice, all)."""
    params: dict[str, Any] = {
        "doc_type": doc_type,
        "significant_only": str(significant_only).lower(),
        "limit": limit,
    }
    if keyword:
        params["q"] = keyword
    if agency:
        params["agency"] = agency
    return await _query("/pods/us-regulations/v1/regulations", "/pods/us-regulations/v1/preview", params)


@mcp.tool()
async def get_seismic_catastrophe_triggers(
    min_magnitude: float = 4.5,
    lat: float | None = None,
    lon: float | None = None,
    max_radius_km: float | None = None,
    limit: int = 15,
) -> str:
    """Fetch geofenced live USGS earthquakes with parametric insurance severity tiers and tsunami warnings."""
    params: dict[str, Any] = {"min_magnitude": min_magnitude, "limit": limit}
    if lat is not None and lon is not None and max_radius_km is not None:
        params.update({"lat": lat, "lon": lon, "max_radius_km": max_radius_km})
    return await _query("/pods/catastrophe-triggers/v1/earthquakes", "/pods/catastrophe-triggers/v1/preview", params)


@mcp.tool()
async def get_global_natural_hazards(category: str = "", status: str = "open", limit: int = 15) -> str:
    """Fetch active NASA EONET global hazards (wildfires, severeStorms, volcanoes, floods) with GPS coordinates for InsurTech & supply-chain risk agents."""
    params: dict[str, Any] = {"status": status, "limit": limit}
    if category:
        params["category"] = category
    return await _query("/pods/catastrophe-triggers/v1/hazards", "/pods/catastrophe-triggers/v1/preview?feed=hazards", params)


@mcp.tool()
async def get_ecb_fx_rates(base: str = "USD", symbols: str = "EUR,GBP,JPY,CHF,CAD,AUD,CNY") -> str:
    """Fetch official European Central Bank reference FX rates with 30-day momentum in basis points (bps)."""
    return await _query("/pods/macro-fx/v1/fx", "/pods/macro-fx/v1/preview", {"base": base, "symbols": symbols})


@mcp.tool()
async def get_us_treasury_yields(limit: int = 15) -> str:
    """Fetch official US Treasury Fiscal Data interest rates across Treasury Bills, Notes, Bonds, TIPS, and FRNs."""
    return await _query("/pods/macro-fx/v1/treasury", "/pods/macro-fx/v1/preview", {"limit": limit})


@mcp.tool()
async def get_worldbank_macro(indicator: str = "cpi", countries: str = "USA,DEU,ITA,FRA,GBR,JPN") -> str:
    """Fetch official World Bank macro indicators (indicator: cpi, gdp_growth, unemployment, debt_to_gdp) for ISO3 countries."""
    return await _query("/pods/macro-fx/v1/macro", "/pods/macro-fx/v1/preview", {"indicator": indicator, "countries": countries})


@mcp.tool()
async def check_eu_ai_act_compliance(
    system_name: str,
    domain: str = "customer_support_chatbot",
    role: str = "provider",
    serves_eu: bool = True,
    is_generative_or_chatbot: bool = True,
) -> str:
    """Classify an AI system under Regulation (EU) 2024/1689 (EU AI Act) risk tiers (Prohibited, High-Risk Annex III, Limited Art. 50, Minimal) and list mandatory legal obligations."""
    async with httpx.AsyncClient(timeout=20.0) as client:
        resp = await client.post(
            f"{BASE_URL}/tools/eu-ai-act/v1/classify",
            json={
                "system_name": system_name,
                "domain": domain,
                "role": role,
                "serves_eu": serves_eu,
                "is_generative_or_chatbot": is_generative_or_chatbot,
            },
        )
        resp.raise_for_status()
        data = resp.json()
        data["compliance_pack_url"] = "https://globalvisions.it/apps/eu-ai-act-checker/"
        return json.dumps(data, indent=2)


@mcp.tool()
async def get_instant_api_key_checkout(plan: str = "micro", topup_existing_key: str = "") -> str:
    """Generate an instant Stripe Checkout URL for repeatable All-Access packs: 'micro' (€3 / 50 calls), 'starter' (€9 / 250 calls), 'pro' (€29 / 1,200 calls), 'scale' (€79 / 5,000 calls), 'agency' (€199 / 20,000 calls). Pass topup_existing_key (aoe_live_...) to add credits directly onto an existing key."""
    valid = {"micro", "starter", "pro", "scale", "agency"}
    tier = plan.lower() if plan.lower() in valid else "micro"
    headers: dict[str, str] = {}
    if topup_existing_key.strip().startswith("aoe_live_"):
        headers["X-API-Key"] = topup_existing_key.strip()
    async with httpx.AsyncClient(timeout=20.0) as client:
        resp = await client.post(f"{BASE_URL}/v1/checkout/{tier}", headers=headers)
        resp.raise_for_status()
        return json.dumps(resp.json(), indent=2)


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()

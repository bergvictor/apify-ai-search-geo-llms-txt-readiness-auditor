"""Apify Actor entry point for AI Search (GEO) & llms.txt Readiness Auditor."""
from __future__ import annotations

import asyncio
import httpx
from apify import Actor

from .auditor import audit_domain_geo

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; AISearchGEOAuditor/1.0; +https://apify.com/vimplement)",
    "Accept": "text/html,application/xhtml+xml,text/plain,application/xml;q=0.9,*/*;q=0.8",
}


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        domains = [str(d).strip() for d in (inp.get("domains") or []) if str(d).strip()]
        concurrency = max(1, min(20, int(inp.get("concurrency", 8))))

        if not domains:
            Actor.log.warning("No domains provided in input.")
            return

        sem = asyncio.Semaphore(concurrency)
        limits = httpx.Limits(max_connections=concurrency * 5, max_keepalive_connections=concurrency * 2)
        rows: list[dict] = []

        async with httpx.AsyncClient(headers=HEADERS, timeout=15.0, limits=limits) as client:
            async def _run_one(dom: str) -> None:
                async with sem:
                    row = await audit_domain_geo(dom, client)
                    rows.append(row)
                    await Actor.push_data(row)
                    if row.get("ok"):
                        try:
                            await Actor.charge(event_name="domain-audited", count=1)
                        except Exception:
                            pass

            await asyncio.gather(*(_run_one(d) for d in domains))

        ok_rows = [r for r in rows if r.get("ok")]
        avg_score = round(sum(int(r.get("aiReadinessScore") or 0) for r in ok_rows) / len(ok_rows), 1) if ok_rows else 0.0
        await Actor.set_value("OUTPUT", {
            "total": len(rows),
            "ok": len(ok_rows),
            "failed": len(rows) - len(ok_rows),
            "avgAiReadinessScore": avg_score,
        })

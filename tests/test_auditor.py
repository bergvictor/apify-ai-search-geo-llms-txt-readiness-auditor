import asyncio
import httpx

from src.auditor import audit_domain_geo, parse_robots_ai_access


def test_parse_robots_blocks_specific_ai_bots():
    robots = """
User-agent: *
Allow: /

User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /
Sitemap: https://acme.test/sitemap.xml
"""
    access, sitemaps = parse_robots_ai_access(robots)
    assert access["GPTBot"] is False
    assert access["ClaudeBot"] is False
    assert access["PerplexityBot"] is True
    assert sitemaps == ["https://acme.test/sitemap.xml"]


def test_audit_domain_geo_scores_llms_schema_and_sitemap():
    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path == "/":
            html = (
                "<html><head><title>Acme</title><meta name='description' content='AI platform'>"
                "<meta property='og:title' content='Acme'><link rel='canonical' href='https://acme.test/'>"
                "<script type='application/ld+json'>{\"@type\":\"Organization\",\"name\":\"Acme\"}</script>"
                "</head><body><main>" + ("word " * 200) + "</main></body></html>"
            )
            return httpx.Response(200, text=html, headers={"content-type": "text/html"})
        if req.url.path == "/robots.txt":
            return httpx.Response(200, text="User-agent: *\nAllow: /\n", headers={"content-type": "text/plain"})
        if req.url.path == "/llms.txt":
            return httpx.Response(200, text="# Acme Docs\n- https://acme.test/docs\n", headers={"content-type": "text/plain"})
        if req.url.path == "/llms-full.txt":
            return httpx.Response(404)
        if req.url.path == "/sitemap.xml":
            return httpx.Response(200, text="<urlset><url><loc>https://acme.test/</loc></url></urlset>", headers={"content-type": "application/xml"})
        return httpx.Response(404)

    async def _run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
            return await audit_domain_geo("https://acme.test", c, check_dns=False)

    row = asyncio.run(_run())
    assert row["ok"] is True
    assert row["hasLlmsTxt"] is True
    assert row["hasSitemapXml"] is True
    assert "Organization" in row["schemaTypes"]
    assert row["aiReadinessScore"] == 95
    assert row["grade"] == "A+"

# AI Search (GEO) & llms.txt Readiness Auditor: GPTBot, ClaudeBot & Schema (n8n / MCP)


[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/I_OGT5zYicU/maxresdefault.jpg)](https://youtu.be/I_OGT5zYicU)
> **Watch the live walkthrough:** [How to Audit AI Search (GEO), GPTBot & llms.txt Automatically (n8n + MCP Demo)](https://youtu.be/I_OGT5zYicU)
> **Try 1 domain free in your browser (zero signup):** https://vimplement-tools.pages.dev/ai-search-checker/
Fast, zero-proxy **AI Search / Generative Engine Optimization (GEO / AEO) readiness auditor** for SEO agencies, growth teams, **n8n / Make workflows**, and **Model Context Protocol (MCP)** agents. Audit any website in ~1.5 seconds to see whether **ChatGPT, Perplexity, Claude, and Google AI Overviews** can crawl, parse, and cite it — priced at **`$0.005` per domain (`$5/1k`)**.

## What it audits per domain
- **10 Major AI Crawler Access Rules (`robots.txt`)** — Evaluates RFC 9309 allow/disallow precedence for `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `Claude-Web`, `PerplexityBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`, and `Bytespider`.
- **`/llms.txt` & `/llms-full.txt` Detection** — Verifies real plain-text/Markdown AI index files (ignoring HTML soft-404 traps) and counts indexed links.
- **`/sitemap.xml` & Declared Sitemap Parsing** — Validates XML sitemaps and URL counts.
- **Structured Data & SSR Readiness** — Extracts `Schema.org` JSON-LD types (`Organization`, `Product`, `FAQPage`, `SoftwareApplication`), meta descriptions, OpenGraph tags, canonical links, and server-rendered visible word count.
- **0–100 `aiReadinessScore`, Letter Grade (`A+` to `F`), and Prioritized Fix List** — Ready to drop directly into client SEO audit decks or automated agency outreach.

## Example Input
```json
{
  "domains": [
    "https://stripe.com",
    "https://modelcontextprotocol.io",
    "https://anthropic.com"
  ],
  "concurrency": 8
}
```

## Quickstart: AI Agents (Apify MCP Server)
- Server URL: `https://mcp.apify.com/?actors=vimplement/ai-search-geo-llms-txt-readiness-auditor`

## Fair Pay-Per-Event Pricing
- **`$0.005` per audited domain** (`$5.00` per 1,000 domains; unreachable domains are never charged)
- **`$0.001` Actor start fee**

## More Fast Zero-Proxy Actors by vimplement
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown chunks (`$2/1k`).
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — B2B emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Live MX/SPF/DMARC & gateway detection (`$3/1k`).
- [Norway Brreg B2B Company & CEO Registry Scraper](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper) — Official Norwegian companies, new startups & CEO roles (`$5/1k`).
- [Shopify Store Product, Price, Discount & Stock Scraper](https://apify.com/vimplement/shopify-store-product-catalog-monitor) — Fast DTC price, discount & stock monitor (`$1/1k`).
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion.
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor.
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$5/1k`).
- [15 Free n8n Workflows & MCP Configs](https://github.com/bergvictor/vimplement-mcp-toolkit) — Ready-to-import n8n workflows & Claude/Cursor MCP configs for all [16+ Zero-Proxy Apify APIs](https://apify.com/vimplement).
- [14 Free Live Browser Tools](https://vimplement-tools.pages.dev) — Zero-signup browser tools across all vimplement data pipelines.

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation

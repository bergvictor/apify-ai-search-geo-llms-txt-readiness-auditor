# AI Search (GEO) & llms.txt Readiness Auditor: GPTBot, ClaudeBot & Schema (n8n / MCP)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/I_OGT5zYicU/maxresdefault.jpg)](https://youtu.be/I_OGT5zYicU)
> **Watch the live walkthrough:** [How to Audit AI Search (GEO), GPTBot & llms.txt Automatically (n8n + MCP Demo)](https://youtu.be/I_OGT5zYicU)

Fast, zero-proxy **AI Search / Generative Engine Optimization (GEO / AEO) readiness auditor** for SEO agencies, growth teams, **n8n / Make workflows**, and **Model Context Protocol (MCP)** agents. Audit any website in ~1.5 seconds to see whether **ChatGPT, Perplexity, Claude, and Google AI Overviews** can crawl, parse, and cite it — priced at **`$5 / 1,000` domains** (`$0.005/domain`, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free AI Search (GEO) & llms.txt Readiness Checker](https://vimplement-tools.pages.dev/ai-search-checker/)
> - **BOFU Comparison & Guide:** [B2B Lead Enrichment & RAG API Suite (vs Clay & Apollo)](https://vimplement-tools.pages.dev/b2b-lead-enrichment-rag-api/) · [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Pipeline Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=b2b)

## Why Use This API vs Otterly AI, Peec AI & Screaming Frog

| Feature | This Actor (`vimplement`) | Otterly AI | Peec AI | Screaming Frog |
| --- | --- | --- | --- | --- |
| **Pricing** | **`$5 / 1,000` domains** (`$0.005/domain`, `$0/mo`) | `~$29–$489/mo` prompt plans | `~$95–$495+/mo` tiers | `$279/yr` per desktop license |
| **Audit Scope** | **Live `robots.txt` (10 AI bots), `/llms.txt`, Schema & SSR** | Brand prompt-tracking dashboard | Prompt & brand visibility tracking | Full desktop SEO spider crawl |
| **AI Crawler Precedence** | **RFC 9309 check for `GPTBot`, `ClaudeBot`, `PerplexityBot`+** | Not a bulk `robots.txt` auditor | Not a bulk `robots.txt` auditor | Single-user desktop rules setup |
| **`/llms.txt` Validation** | **Verifies real text/Markdown (skips HTML soft-404s)** | Manual / not bulk-audited | Manual / not bulk-audited | Custom extraction required |
| **Failed / Unreachable Sites** | **`$0` charged** (zero proxies, ~1.5s/domain) | Monthly credit / prompt quota | Monthly prompt quota | Runs on your local machine/IP |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | Dashboard / no native MCP | Dashboard / no native MCP | Desktop CLI / no native MCP |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "ai-search-geo-auditor": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/ai-search-geo-llms-txt-readiness-auditor",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~ai-search-geo-llms-txt-readiness-auditor/run-sync-get-dataset-items`
- **Done-For-You 48h GEO Audit Pipeline (`$299` flat):** [Get automated client GEO audits wired into HubSpot, Clay, Slack, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=b2b) — `$0` retainer.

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

## Fair Pay-Per-Event Pricing
- **`$0.005` per audited domain** (`domain-audited` — `$5.00` per 1,000 domains; unreachable domains are never charged)
- **`$0.001` Actor start fee**

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [Free AI Search (GEO) & llms.txt Checker](https://vimplement-tools.pages.dev/ai-search-checker/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom Slack / HubSpot / Clay / n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=b2b) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown chunks (`$2/1k`).
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — B2B emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Live MX/SPF/DMARC & gateway detection (`$3/1k`).
- [Norway Brreg B2B Company & CEO Registry Scraper](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper) — Official Norwegian companies, new startups & CEO roles (`$5/1k`).
- [Shopify Store Product, Price, Discount & Stock Scraper](https://apify.com/vimplement/shopify-store-product-catalog-monitor) — Fast DTC price, discount & stock monitor (`$1/1k`).
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion.
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor.
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$5/1k`).
- [Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement) — AI Search GEO, RAG Markdown, B2B lead gen, ATS jobs, SEC Form 13F/4/D, USASpending, SAM.gov, Federal Register, OpenFDA, EU TED & ClinicalTrials.

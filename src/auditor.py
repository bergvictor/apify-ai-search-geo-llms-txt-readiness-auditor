"""Zero-proxy AI Search (GEO) & llms.txt readiness auditor for SEO agencies, n8n, and MCP agents."""
from __future__ import annotations

import asyncio
import ipaddress
import json
import re
import socket
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

import httpx
from bs4 import BeautifulSoup

AI_BOTS = [
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "Claude-Web",
    "PerplexityBot",
    "Google-Extended",
    "Applebot-Extended",
    "CCBot",
    "Bytespider",
]

LLMS_URL_RE = re.compile(r"https?://[^\s\)\]>\"']+")


def normalize_origin(raw: str) -> tuple[str, str]:
    s = raw.strip()
    if not s:
        return "", ""
    if not re.match(r"^https?://", s, re.I):
        s = "https://" + s
    p = urlparse(s)
    if not p.netloc:
        return "", ""
    host = p.netloc.lower().split(":", 1)[0]
    return f"{p.scheme.lower()}://{p.netloc.lower()}", host


def is_public_host(hostname: str) -> bool:
    if not hostname or hostname.lower() in {"localhost", "localhost.localdomain"}:
        return False
    try:
        infos = socket.getaddrinfo(hostname, None)
    except OSError:
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return False
    return True


def parse_robots_ai_access(robots_text: str) -> tuple[dict[str, bool], list[str]]:
    """Evaluate robots.txt root-path allow/disallow rules for major AI search & training crawlers."""
    groups: list[tuple[list[str], list[tuple[str, str]]]] = []
    cur_agents: list[str] = []
    cur_rules: list[tuple[str, str]] = []
    sitemaps: list[str] = []

    for raw_line in robots_text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        k, v = line.split(":", 1)
        key, val = k.strip().lower(), v.strip()
        if key == "sitemap" and val:
            sitemaps.append(val)
        elif key == "user-agent":
            if cur_rules:
                groups.append((cur_agents, cur_rules))
                cur_agents, cur_rules = [], []
            cur_agents.append(val.lower())
        elif key in ("allow", "disallow") and cur_agents:
            cur_rules.append((key, val))
    if cur_agents:
        groups.append((cur_agents, cur_rules))

    def _is_allowed(bot_low: str) -> bool:
        exact_rules = [r for agents, rules in groups if bot_low in agents for r in rules]
        rules = exact_rules if exact_rules else [r for agents, rules in groups if "*" in agents for r in rules]
        if not rules:
            return True
        # Check root path "/" using RFC 9309 longest-match precedence (Allow wins tie)
        best_len = -1
        allowed = True
        for directive, path in rules:
            if path == "" and directive == "disallow":
                continue
            if path in ("/", "/*"):
                plen = len(path)
                if plen > best_len or (plen == best_len and directive == "allow"):
                    best_len = plen
                    allowed = directive == "allow"
        return allowed

    access = {bot: _is_allowed(bot.lower()) for bot in AI_BOTS}
    return access, sitemaps


def _is_plain_text_doc(r: httpx.Response) -> bool:
    if r.status_code != 200:
        return False
    ctype = r.headers.get("content-type", "").lower()
    if "html" in ctype:
        return False
    head = r.text.lstrip()[:80].lower()
    if head.startswith(("<!doctype", "<html", "<head", "<body")):
        return False
    return len(r.text.strip()) >= 20


def extract_html_geo_signals(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    meta_desc = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
    has_desc = bool(meta_desc and str(meta_desc.get("content") or "").strip())
    has_og = bool(soup.find("meta", attrs={"property": re.compile("^og:", re.I)}))
    has_canon = bool(soup.find("link", attrs={"rel": lambda v: v and "canonical" in [x.lower() for x in (v if isinstance(v, list) else [v])]}))

    schema_types: set[str] = set()

    def _walk_ld(obj: object) -> None:
        if isinstance(obj, list):
            for it in obj:
                _walk_ld(it)
        elif isinstance(obj, dict):
            rt = obj.get("@type")
            for t in (rt if isinstance(rt, list) else [rt]):
                if isinstance(t, str) and t.strip():
                    schema_types.add(t.strip())
            for v in obj.values():
                if isinstance(v, (dict, list)):
                    _walk_ld(v)

    for sc in soup.find_all("script", attrs={"type": re.compile(r"ld\+json", re.I)}):
        raw_ld = sc.string or sc.get_text()
        if raw_ld and len(raw_ld) <= 200_000:
            try:
                _walk_ld(json.loads(raw_ld))
            except Exception:
                pass

    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
    visible_text = soup.get_text(" ", strip=True)
    words = len(re.findall(r"\S+", visible_text))

    return {
        "hasMetaDescription": has_desc,
        "hasOpenGraph": has_og,
        "hasCanonical": has_canon,
        "schemaTypes": sorted(schema_types)[:20],
        "visibleWordCount": words,
    }


def _count_sitemap_locs(xml_text: str) -> int:
    if "<" not in xml_text[:200]:
        return 0
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return 0
    return sum(1 for el in root.iter() if el.tag.endswith("loc") and (el.text or "").strip())


def compute_geo_score(row: dict) -> tuple[int, str, list[str]]:
    score = 0
    recs: list[str] = []

    if row["hasLlmsTxt"]:
        score += 20
    else:
        recs.append("Publish /llms.txt to give ChatGPT, Claude & Perplexity an index of key pages")
    if row["hasLlmsFullTxt"]:
        score += 5

    # Search bots matter most for AI citations (OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot)
    search_bots = ("OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "GPTBot")
    allowed_search = sum(1 for b in search_bots if row["aiBotsAllowed"].get(b, True))
    score += round((allowed_search / len(search_bots)) * 25)
    if allowed_search < len(search_bots):
        blocked = [b for b in search_bots if not row["aiBotsAllowed"].get(b, True)]
        recs.append(f"Unblock AI search crawlers in robots.txt ({', '.join(blocked)})")

    if row["hasSitemapXml"] and row["sitemapUrlsFound"] > 0:
        score += 15
    else:
        recs.append("Expose a valid XML /sitemap.xml and declare it in robots.txt")

    if row["schemaTypes"]:
        score += 15
    else:
        recs.append("Add Schema.org JSON-LD (Organization, Product, FAQPage, or SoftwareApplication)")

    if row["visibleWordCount"] >= 150:
        score += 10
    else:
        recs.append("Ensure core content renders server-side HTML (low SSR word count hurts AI crawlers)")

    meta_pts = (4 if row["hasMetaDescription"] else 0) + (3 if row["hasOpenGraph"] else 0) + (3 if row["hasCanonical"] else 0)
    score += meta_pts
    if not row["hasMetaDescription"]:
        recs.append("Add a concise meta description summarizing product value and pricing")

    score = max(0, min(100, score))
    grade = "A+" if score >= 92 else "A" if score >= 82 else "B" if score >= 70 else "C" if score >= 55 else "D" if score >= 40 else "F"
    return score, grade, recs[:5]


async def audit_domain_geo(raw_domain: str, client: httpx.AsyncClient, *, check_dns: bool = True) -> dict:
    origin, host = normalize_origin(raw_domain)
    domain = host.removeprefix("www.")
    if not origin:
        return {"domain": raw_domain, "url": raw_domain, "ok": False, "aiReadinessScore": 0, "grade": "F", "error": "invalid_url"}
    if check_dns and not is_public_host(host):
        return {"domain": domain, "url": origin, "ok": False, "aiReadinessScore": 0, "grade": "F", "error": "blocked_or_unresolvable_host"}

    async def _safe_get(url: str) -> httpx.Response | None:
        try:
            return await client.get(url, follow_redirects=True)
        except Exception:
            return None

    home_r, robots_r, llms_r, llms_full_r, sm_r = await asyncio.gather(
        _safe_get(origin + "/"),
        _safe_get(origin + "/robots.txt"),
        _safe_get(origin + "/llms.txt"),
        _safe_get(origin + "/llms-full.txt"),
        _safe_get(origin + "/sitemap.xml"),
    )

    if home_r is None or home_r.status_code >= 400:
        code = home_r.status_code if home_r is not None else 0
        return {
            "domain": domain, "url": origin, "ok": False, "aiReadinessScore": 0, "grade": "F",
            "hasLlmsTxt": False, "hasLlmsFullTxt": False, "llmsTxtLinks": 0, "hasRobotsTxt": False,
            "hasSitemapXml": False, "sitemapUrlsFound": 0, "aiBotsAllowed": {}, "blockedAiBots": [],
            "schemaTypes": [], "hasMetaDescription": False, "hasOpenGraph": False, "hasCanonical": False,
            "visibleWordCount": 0, "recommendations": [], "error": f"http_{code}" if code else "unreachable",
        }

    has_robots = bool(robots_r and _is_plain_text_doc(robots_r))
    ai_access, declared_sitemaps = parse_robots_ai_access(robots_r.text) if has_robots and robots_r else ({b: True for b in AI_BOTS}, [])
    blocked_bots = [b for b, ok in ai_access.items() if not ok]

    has_llms = bool(llms_r and _is_plain_text_doc(llms_r))
    llms_links = len(set(LLMS_URL_RE.findall(llms_r.text))) if has_llms and llms_r else 0
    has_llms_full = bool(llms_full_r and _is_plain_text_doc(llms_full_r))

    sitemap_locs = _count_sitemap_locs(sm_r.text) if (sm_r and sm_r.status_code == 200) else 0
    if sitemap_locs == 0 and declared_sitemaps:
        alt_sm = await _safe_get(declared_sitemaps[0])
        if alt_sm and alt_sm.status_code == 200:
            sitemap_locs = _count_sitemap_locs(alt_sm.text)

    html_sig = extract_html_geo_signals(home_r.text)
    row = {
        "domain": domain,
        "url": str(home_r.url),
        "ok": True,
        "hasLlmsTxt": has_llms,
        "hasLlmsFullTxt": has_llms_full,
        "llmsTxtLinks": llms_links,
        "hasRobotsTxt": has_robots,
        "hasSitemapXml": sitemap_locs > 0,
        "sitemapUrlsFound": sitemap_locs,
        "aiBotsAllowed": ai_access,
        "blockedAiBots": blocked_bots,
        **html_sig,
        "error": None,
    }
    score, grade, recs = compute_geo_score(row)
    row["aiReadinessScore"] = score
    row["grade"] = grade
    row["recommendations"] = recs
    return row

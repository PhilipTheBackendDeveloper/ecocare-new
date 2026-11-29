#!/usr/bin/env python3
"""
scripts/test_seo_comprehensive.py
Validates the complete SEO, AI Search, and Conversion Tracking implementation across EcoCare.
"""

import os
import sys
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST_PROD = ROOT / "dist" / "production"

CANONICAL_PAGES = [
    "index.html", "about1.html", "service1.html", "single-service1.html",
    "single-service2.html", "pest-control.html", "carpet-cleaning.html",
    "upholstery-cleaning.html", "polytank-cleaning.html", "car-interior-cleaning.html",
    "professional-dusting.html", "calculate-form.html", "faq.html", "contact.html",
    "project1.html", "single-project1.html", "privacy-policy.html", "terms-condition.html"
]

passed = 0
failed = 0

def check(condition, desc):
    global passed, failed
    if condition:
        passed += 1
        print(f"  ✓ PASS: {desc}")
    else:
        failed += 1
        print(f"  ✗ FAIL: {desc}")

print("========================================================================")
print("EcoCare Comprehensive SEO, AI Search & Conversion Tracking Audit")
print("========================================================================\n")

print("--- 1. CANONICAL PAGES METADATA & GEO TAGS ---")
for page in CANONICAL_PAGES:
    path = ROOT / page
    check(path.exists(), f"{page} exists in repository root")
    content = path.read_text(encoding="utf-8")
    
    # Title
    t_match = re.search(r"<title>(.*?)</title>", content)
    check(bool(t_match and len(t_match.group(1).strip()) >= 30), f"{page} has descriptive SEO title ({t_match.group(1).strip()[:35] if t_match else 'None'}...)")
    
    # Meta Description
    d_match = re.search(r'<meta\s+name=["\']description["\']\s+content="([^"]*)"', content, re.DOTALL)
    if not d_match:
        d_match = re.search(r"<meta\s+name=['\"]description['\"]\s+content='([^']*)'", content, re.DOTALL)
    check(bool(d_match and len(d_match.group(1).strip()) >= 60), f"{page} has rich meta description ({len(d_match.group(1).strip()) if d_match else 0} chars)")
    
    # Canonical URL
    c_match = re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\'](https://ecocaregh\.com[^"\']*)["\']', content)
    check(bool(c_match), f"{page} has clean HTTPS canonical URL ({c_match.group(1) if c_match else 'None'})")
    
    # Geo Tags
    check('content="GH-AA"' in content, f"{page} has geo.region GH-AA")
    check('content="Accra"' in content, f"{page} has geo.placename Accra")
    check('content="5.6267;-0.2355"' in content, f"{page} has geo.position coordinates")
    check('content="5.6267, -0.2355"' in content, f"{page} has ICBM coordinates")

print("\n--- 2. SCHEMA.ORG JSON-LD & ENTITY DISAMBIGUATION ---")
for page in CANONICAL_PAGES:
    path = ROOT / page
    content = path.read_text(encoding="utf-8")
    ld_matches = re.findall(r'<script\s+type=["\']application/ld\+json["\']>(.*?)</script>', content, re.DOTALL)
    check(len(ld_matches) > 0, f"{page} contains Schema.org JSON-LD block")
    
    parsed = False
    has_disambiguation = False
    has_founder = False
    for raw in ld_matches:
        try:
            data = json.loads(raw.strip())
            parsed = True
            items = data.get("@graph", [data])
            for item in items:
                if item.get("@id") == "https://ecocaregh.com/#organization":
                    if "disambiguatingDescription" in item and "forestry NGO" in item["disambiguatingDescription"]:
                        has_disambiguation = True
                    if "founder" in item and item["founder"].get("name") == "Eric Nana Acquah":
                        has_founder = True
        except Exception:
            pass
            
    check(parsed, f"{page} JSON-LD is valid RFC 8259 JSON")
    check(has_disambiguation, f"{page} includes explicit NGO disambiguation")
    check(has_founder, f"{page} credits Founder & CEO Eric Nana Acquah")

print("\n--- 3. AI SEARCH ASSETS & CRAWLER POLICIES ---")
check((ROOT / "llms.txt").exists(), "Root llms.txt exists")
check((ROOT / "llms-full.txt").exists(), "Root llms-full.txt exists")

robots_txt = (ROOT / "robots.txt").read_text(encoding="utf-8")
check("Allow: /" in robots_txt, "robots.txt welcomes indexers (Allow: /)")
check("Sitemap: https://ecocaregh.com/sitemap.xml" in robots_txt, "robots.txt links canonical sitemap.xml")
check("OAI-SearchBot" in robots_txt, "robots.txt explicitly guides OpenAI search crawler")
check("PerplexityBot" in robots_txt, "robots.txt explicitly guides Perplexity AI crawler")
check("ClaudeBot" in robots_txt, "robots.txt explicitly guides Claude AI crawler")

sitemap_xml = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
check("<loc>https://ecocaregh.com/</loc>" in sitemap_xml, "sitemap.xml contains homepage")
check("image:image" in sitemap_xml, "sitemap.xml includes Google Image Sitemap schema")

print("\n--- 4. CONVERSION TRACKING DATA-ANALYTICS ATTRIBUTES ---")
index_html = (ROOT / "index.html").read_text(encoding="utf-8")
check('data-analytics="call_click"' in index_html, "index.html phone links tagged with data-analytics='call_click'")
check('data-analytics="whatsapp_click"' in index_html, "index.html WhatsApp links tagged with data-analytics='whatsapp_click'")
check('data-analytics="quote_start"' in index_html, "index.html booking CTAs tagged with data-analytics='quote_start'")

contact_html = (ROOT / "contact.html").read_text(encoding="utf-8")
check('data-analytics="call_click"' in contact_html, "contact.html phone links tagged with data-analytics='call_click'")
check('data-analytics="whatsapp_click"' in contact_html, "contact.html WhatsApp links tagged with data-analytics='whatsapp_click'")

print("\n========================================================================")
print(f"AUDIT SUMMARY: {passed} passed | {failed} failed")
print("========================================================================")

if failed > 0:
    sys.exit(1)

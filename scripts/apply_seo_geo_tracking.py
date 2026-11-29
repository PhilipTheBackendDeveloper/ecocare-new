#!/usr/bin/env python3
"""
scripts/apply_seo_geo_tracking.py
Enhances all canonical HTML files with:
1. Geo-location meta tags (GH-AA, Accra, coordinates)
2. Disambiguation, founder, and sameAs in Schema.org JSON-LD
3. Expands short meta descriptions (e.g. about1.html)
4. Adds data-analytics conversion tracking to calls, WhatsApp, and quote buttons
"""

import os
import re
import json

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

GEO_TAGS = """    <!-- Geographic Location Meta Tags for Greater Accra, Ghana -->
    <meta name="geo.region" content="GH-AA">
    <meta name="geo.placename" content="Accra">
    <meta name="geo.position" content="5.6267;-0.2355">
    <meta name="ICBM" content="5.6267, -0.2355">"""

DISAMBIGUATION_TEXT = "Ghanaian commercial and residential cleaning, carpet extraction, sofa shampooing, fumigation, and water tank cleaning company founded in 2014 by Eric Nana Acquah, headquartered in Achimota Mile 7, Accra. Not affiliated with EcoCare Ghana (ecocareghana.org), an environmental forestry NGO."

FOUNDER_OBJECT = {
    "@type": "Person",
    "name": "Eric Nana Acquah",
    "jobTitle": "CEO & Founder"
}

SAME_AS_LINKS = [
    "https://www.facebook.com/profile.php?id=100006412849415",
    "https://www.tiktok.com/@ecocarecompanylimited",
    "https://www.youtube.com/channel/UCdJfEIsRCxYaOnnmhbs2kcA"
]

CANONICAL_PAGES = [
    "index.html",
    "about1.html",
    "service1.html",
    "single-service1.html",
    "single-service2.html",
    "pest-control.html",
    "carpet-cleaning.html",
    "upholstery-cleaning.html",
    "polytank-cleaning.html",
    "car-interior-cleaning.html",
    "professional-dusting.html",
    "calculate-form.html",
    "faq.html",
    "contact.html",
    "project1.html",
    "single-project1.html",
    "privacy-policy.html",
    "terms-condition.html"
]

def enhance_page(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Geo tags injection in <head>
    if '<meta name="geo.region"' not in content:
        # Insert after <meta name="viewport" ...>
        viewport_pattern = r'(<meta name=["\']viewport["\'][^>]*>)'
        match = re.search(viewport_pattern, content)
        if match:
            content = content[:match.end()] + "\n" + GEO_TAGS + content[match.end():]
            print(f"  + Added Geo tags to {os.path.basename(filepath)}")

    # 2. Fix about1.html meta description if too short
    if os.path.basename(filepath) == "about1.html":
        short_desc = '<meta name="description" content="Learn about EcoCare...">'
        better_desc = '<meta name="description"\n        content="Learn about EcoCare Cleaning Services Limited, Ghana\'s trusted environmental and facility care specialists established in 2014. Professional, vetted cleaning in Accra.">'
        if short_desc in content:
            content = content.replace(short_desc, better_desc)
            print("  + Expanded about1.html meta description")

    # 3. Enhance JSON-LD Schema.org
    json_ld_matches = list(re.finditer(r'<script type=["\']application/ld\+json["\']>(.*?)</script>', content, re.DOTALL))
    for m in json_ld_matches:
        raw_json = m.group(1).strip()
        try:
            data = json.loads(raw_json)
            changed = False
            
            # Helper to update an organization node
            def update_org_node(node):
                nonlocal changed
                types = node.get("@type", [])
                if isinstance(types, str):
                    types = [types]
                if any(t in ["Organization", "LocalBusiness", "CleaningService"] for t in types):
                    if node.get("disambiguatingDescription") != DISAMBIGUATION_TEXT:
                        node["disambiguatingDescription"] = DISAMBIGUATION_TEXT
                        changed = True
                    if "founder" not in node:
                        node["founder"] = FOUNDER_OBJECT
                        changed = True
                    if node.get("foundingDate") != "2014-09-19":
                        node["foundingDate"] = "2014-09-19"
                        changed = True
                    if "sameAs" not in node:
                        node["sameAs"] = SAME_AS_LINKS
                        changed = True
            
            if "@graph" in data:
                for item in data["@graph"]:
                    update_org_node(item)
            else:
                update_org_node(data)
                
            if changed:
                new_json_str = json.dumps(data, indent=2, ensure_ascii=False)
                content = content[:m.start(1)] + "\n" + new_json_str + "\n    " + content[m.end(1):]
                print(f"  + Enhanced Schema.org JSON-LD in {os.path.basename(filepath)}")
        except Exception as e:
            print(f"  ! Warning parsing JSON-LD in {os.path.basename(filepath)}: {e}")

    # 4. Conversion tracking data-attributes
    # Phone links: tel:+233...
    def add_call_tracking(match):
        tag = match.group(0)
        if 'data-analytics' not in tag:
            tag = tag[:-1] + ' data-analytics="call_click">'
        return tag

    content = re.sub(r'<a\s+[^>]*href=["\']tel:[^"\']+["\'][^>]*>', add_call_tracking, content)

    # WhatsApp links
    def add_whatsapp_tracking(match):
        tag = match.group(0)
        if 'data-analytics' not in tag:
            tag = tag[:-1] + ' data-analytics="whatsapp_click">'
        return tag

    content = re.sub(r'<a\s+[^>]*href=["\'][^"\']*wa\.me[^"\']*["\'][^>]*>', add_whatsapp_tracking, content)

    # Booking buttons pointing to calculate-form.html
    def add_quote_start_tracking(match):
        tag = match.group(0)
        if 'data-analytics' not in tag and ('btn' in tag or 'header-top-btn' in tag or 'mobile-menu-book-btn' in tag):
            tag = tag[:-1] + ' data-analytics="quote_start">'
        return tag

    content = re.sub(r'<a\s+[^>]*href=["\']calculate-form\.html["\'][^>]*>', add_quote_start_tracking, content)

    # Forms with id calculate-form or quote-form
    def add_form_submit_tracking(match):
        tag = match.group(0)
        if 'data-analytics' not in tag:
            tag = tag[:-1] + ' data-analytics="quote_submit">'
        return tag

    content = re.sub(r'<form\s+[^>]*id=["\'](?:calculate-form|contact-form|quote-form)["\'][^>]*>', add_form_submit_tracking, content)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

for p in CANONICAL_PAGES:
    full_path = os.path.join(BASE_DIR, p)
    if os.path.exists(full_path):
        enhance_page(full_path)

print("SEO, Geo tags, and Analytics enhancements complete!")

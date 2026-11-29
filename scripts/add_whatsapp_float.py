#!/usr/bin/env python3
"""
scripts/add_whatsapp_float.py
Injects a high-converting, accessible floating WhatsApp widget into all canonical HTML pages,
and adds WhatsApp to the header topbar for instant conversions.
"""

import os
import glob
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

WHATSAPP_FLOAT_HTML = """    <!-- Floating WhatsApp Quick Connect Button for Greater Accra -->
    <a href="https://wa.me/233249014253?text=Hello%20EcoCare,%20I%20would%20like%20to%20inquire%20about%20your%20cleaning%20services."
       class="ecocare-whatsapp-float"
       target="_blank"
       rel="noopener noreferrer"
       aria-label="Chat with EcoCare Cleaning Services on WhatsApp"
       data-analytics="whatsapp_click">
        <i class="fab fa-whatsapp"></i>
    </a>
"""

CANONICAL_PAGES = [
    "index.html", "about1.html", "service1.html", "single-service1.html",
    "single-service2.html", "pest-control.html", "carpet-cleaning.html",
    "upholstery-cleaning.html", "polytank-cleaning.html", "car-interior-cleaning.html",
    "professional-dusting.html", "calculate-form.html", "faq.html", "contact.html",
    "project1.html", "single-project1.html", "privacy-policy.html", "terms-condition.html"
]

for p in CANONICAL_PAGES:
    filepath = os.path.join(BASE_DIR, p)
    if not os.path.exists(filepath):
        continue
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Add floating WhatsApp button if not present
    if "ecocare-whatsapp-float" not in content:
        # Insert before </body> or before <!-- Modernize js --> / scripts
        if "</body>" in content:
            content = content.replace("</body>", WHATSAPP_FLOAT_HTML + "</body>")
            print(f"  + Added floating WhatsApp button to {p}")

    # 2. Add WhatsApp link to topbar header if missing
    if 'header-top-right' in content and 'wa.me' not in content:
        pattern = r'(<a\s+href=["\']tel:\+233249014253["\'][^>]*>.*?</a>)'
        replacement = r'\1\n                                    <a href="https://wa.me/233249014253" target="_blank" rel="noopener noreferrer" class="text-white mr-3 font-weight-bold" style="font-size: 14px;" data-analytics="whatsapp_click"><i class="fab fa-whatsapp mr-1"></i> WhatsApp</a>'
        content = re.sub(pattern, replacement, content)
        print(f"  + Added header WhatsApp link to {p}")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

print("WhatsApp floating widgets and header links deployed!")

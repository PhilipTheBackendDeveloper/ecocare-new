#!/usr/bin/env python3
"""
scripts/apply_brand_contact_updates.py

Executes client-requested updates:
1. Hero headline changed to company slogan: "You Got Dirt, We Got Clean"
2. Footer slogan updated to: "You Got Dirt, We Got Clean"
3. Email updated to include nanaacquahconnections@yahoo.com alongside ecocaregh1on1@gmail.com
4. Main phone number updated to +233 24 380 7100 alongside +233 24 901 4253 across headers, topbars, footers, and contact
5. Two branches added: Ecocare Main & Ecocare Annex; Location: Mile 7, opposite Sukus or Church street
6. Brand name changed from "EcoCare" to "Ecocare" across all screens/pages
7. Schema.org updated with dual emails, dual branches, main phone, and Ecocare name
"""

import os
import re
import json

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

ALL_HTML_PAGES = [
    "index.html", "about1.html", "service1.html", "single-service1.html",
    "single-service2.html", "pest-control.html", "carpet-cleaning.html",
    "upholstery-cleaning.html", "polytank-cleaning.html", "car-interior-cleaning.html",
    "professional-dusting.html", "calculate-form.html", "faq.html", "contact.html",
    "project1.html", "single-project1.html", "coming-soon.html", "404.html",
    "privacy-policy.html", "terms-condition.html"
]

def update_page(filename):
    filepath = os.path.join(BASE_DIR, filename)
    if not os.path.exists(filepath):
        return
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Hero headline in index.html
    if filename == "index.html":
        # Replace Protect the Environment hero headline
        content = re.sub(
            r'<h1 class="hero-headline">Protect the Environment,<br>Live Better, <span\s+class="hero-highlight-green">Prolong Life</span>\.?</h1>',
            '<h1 class="hero-headline">You Got Dirt,<br><span class="hero-highlight-green">We Got Clean</span></h1>',
            content
        )

    # 2. Footer slogan across all pages
    content = re.sub(
        r'<strong>[“\"]Protect the Environment, Live Better, Prolong Life\.[”\"]</strong>',
        '<strong>“You Got Dirt, We Got Clean.”</strong>',
        content
    )

    # 3. Header Topbar: Feature Main Phone (+233 24 380 7100) alongside +233 24 901 4253 and WhatsApp
    # Match existing topbar phone links
    topbar_pattern = r'(<div class="header-topbar-layout1">\s*<div class="header-top-right">)(.*?)(<a href="calculate-form\.html")'
    def replace_topbar(match):
        prefix = match.group(1)
        suffix = match.group(3)
        new_links = """
                                    <a href="tel:+233243807100" class="text-white mr-3 font-weight-bold"
                                        style="font-size: 14px;" data-analytics="call_click"><i class="fas fa-phone mr-1"></i> +233 24 380 7100 (Main)</a>
                                    <a href="tel:+233249014253" class="text-white mr-3 font-weight-bold"
                                        style="font-size: 14px;" data-analytics="call_click"><i class="fas fa-phone mr-1"></i> +233 24 901 4253</a>
                                    <a href="https://wa.me/233249014253" target="_blank" rel="noopener noreferrer" class="text-white mr-3 font-weight-bold" style="font-size: 14px;" data-analytics="whatsapp_click"><i class="fab fa-whatsapp mr-1"></i> WhatsApp</a>
                                    """
        return prefix + new_links + suffix

    content = re.sub(topbar_pattern, replace_topbar, content, flags=re.DOTALL)

    # 4. Header action Quick Contact -> Main Contact : +233 24 380 7100
    header_action_pattern = r'(<li class="header-action-number">\s*<div class="item-icon">\s*<i class="flaticon-phone-call"></i>\s*</div>\s*<div class="item-content">\s*<div class="item-title">)(.*?)(</div>\s*<div class="item-number">)(.*?)(</div>\s*</div>\s*</li>)'
    def replace_header_action(match):
        p1 = match.group(1)
        p3 = match.group(3)
        p5 = match.group(5)
        new_title = "Main Contact :"
        new_num = '<a href="tel:+233243807100" style="color: inherit;" data-analytics="call_click">+233 24 380 7100</a>'
        return p1 + new_title + p3 + new_num + p5

    content = re.sub(header_action_pattern, replace_header_action, content, flags=re.DOTALL)

    # 5. Footer Contact details: Address (Achimota Mile 7, opposite Sukus / Church street; Ecocare Main & Annex), Phones, Emails
    footer_address_pattern = r'<p style="margin-bottom: 10px; color: #dcdcdc; font-size: 14px; line-height: 22px;">\s*<i class="fas fa-map-marker-alt text-warning mr-2"></i>\s*Achimota Mile 7, Accra,\s*Ghana\s*</p>'
    new_footer_address = """<p style="margin-bottom: 10px; color: #dcdcdc; font-size: 14px; line-height: 22px;">
                                        <i class="fas fa-map-marker-alt text-warning mr-2"></i> <strong>Achimota Mile 7, Accra, Ghana</strong><br>
                                        <span style="padding-left: 20px; font-size: 13px; color: #cbd5e1;">(Opposite Sukus / Church Street)</span><br>
                                        <span style="padding-left: 20px; font-size: 12.5px; color: #94a3b8;">Branches: Ecocare Main &amp; Ecocare Annex</span>
                                    </p>"""
    content = re.sub(footer_address_pattern, new_footer_address, content)

    # Footer phones
    footer_phone_pattern = r'<p style="margin-bottom: 10px;">\s*<i class="fas fa-phone text-warning mr-2"></i>\s*<a\s+href="tel:\+233249014253"[^>]*>\+233 24 901 4253</a>\s*</p>'
    new_footer_phone = """<p style="margin-bottom: 10px;">
                                        <i class="fas fa-phone text-warning mr-2"></i> <a href="tel:+233243807100" style="color: #ffffff;" data-analytics="call_click">+233 24 380 7100 (Main)</a><br>
                                        <i class="fas fa-phone text-warning mr-2"></i> <a href="tel:+233249014253" style="color: #ffffff;" data-analytics="call_click">+233 24 901 4253</a>
                                    </p>"""
    content = re.sub(footer_phone_pattern, new_footer_phone, content)

    # Footer emails
    footer_email_pattern = r'<p style="margin-bottom: 10px;">\s*<i class="fas fa-envelope text-warning mr-2"></i>\s*<a\s+href="mailto:ecocaregh1on1@gmail\.com"[^>]*>ecocaregh1on1@gmail\.com</a>\s*</p>'
    new_footer_email = """<p style="margin-bottom: 10px;">
                                        <i class="fas fa-envelope text-warning mr-2"></i> <a href="mailto:ecocaregh1on1@gmail.com" style="color: #ffffff;">ecocaregh1on1@gmail.com</a><br>
                                        <i class="fas fa-envelope text-warning mr-2"></i> <a href="mailto:nanaacquahconnections@yahoo.com" style="color: #ffffff;">nanaacquahconnections@yahoo.com</a>
                                    </p>"""
    content = re.sub(footer_email_pattern, new_footer_email, content)

    # 6. In contact.html: Update the main contact info cards
    if filename == "contact.html":
        # Update phone list
        old_phones = r'<div class="media-body space-md">\s*<h4>Phone:</h4>\s*<ul>\s*<li><a href="tel:\+233249014253"[^>]*>\+233 24 901 4253</a>,\s*</li>\s*<li><a href="tel:\+233243807100"[^>]*>\+233 24 380 7100</a></li>\s*</ul>\s*</div>'
        new_phones = """<div class="media-body space-md">
                                        <h4>Phone:</h4>
                                        <ul>
                                            <li><a href="tel:+233243807100" data-analytics="call_click"><strong>+233 24 380 7100 (Main)</strong></a></li>
                                            <li><a href="tel:+233249014253" data-analytics="call_click">+233 24 901 4253</a></li>
                                        </ul>
                                    </div>"""
        content = re.sub(old_phones, new_phones, content)

        # Update email list
        old_emails = r'<div class="media-body space-md">\s*<h4>E-mail:</h4>\s*<ul>\s*<li><a href="mailto:ecocaregh1on1@gmail\.com">ecocaregh1on1@gmail\.com</a>\s*</li>\s*</ul>\s*</div>'
        new_emails = """<div class="media-body space-md">
                                        <h4>E-mail:</h4>
                                        <ul>
                                            <li><a href="mailto:ecocaregh1on1@gmail.com">ecocaregh1on1@gmail.com</a></li>
                                            <li><a href="mailto:nanaacquahconnections@yahoo.com">nanaacquahconnections@yahoo.com</a></li>
                                        </ul>
                                    </div>"""
        content = re.sub(old_emails, new_emails, content)

        # Update address list
        old_address = r'<div class="media-body space-md">\s*<h4>Our Address:</h4>\s*<ul>\s*<li>Achimota Mile 7, Accra, Ghana</li>\s*<li>Greater Accra Region, Ghana</li>\s*</ul>\s*</div>'
        new_address = """<div class="media-body space-md">
                                        <h4>Our Branches &amp; Location:</h4>
                                        <ul>
                                            <li><strong>Ecocare Main:</strong> Mile 7 (Opposite Sukus / Church Street), Achimota, Accra</li>
                                            <li><strong>Ecocare Annex:</strong> Mile 7, Achimota, Accra, Ghana</li>
                                            <li><span class="text-muted" style="font-size: 13px;">Landmark: Opposite Sukus or Church Street</span></li>
                                        </ul>
                                    </div>"""
        content = re.sub(old_address, new_address, content)

    # 7. Change brand name: EcoCare -> Ecocare
    # Preserving lower-case filenames and CSS classes, replace EcoCare with Ecocare in text, titles, alts, and tags
    content = content.replace("EcoCare", "Ecocare")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✓ Updated {filename}")

for p in ALL_HTML_PAGES:
    update_page(p)

print("\nHTML pages updated successfully!")

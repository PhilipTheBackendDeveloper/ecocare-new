#!/usr/bin/env python3
"""
scripts/add_google_verification.py
Adds the official Google Search Console verification meta tag and IndexNow key for Bing
to all HTML files and distribution outputs.
"""

import os
import glob
import re

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

GSC_META_TAG = '    <!-- Google Search Console Ownership Verification -->\n    <meta name="google-site-verification" content="VxCO11axHG16y0e12nJSnAKInL4He61hLGcoNsQFj2Q">'

ALL_HTML_PAGES = sorted(glob.glob(os.path.join(BASE_DIR, "*.html")))

for filepath in ALL_HTML_PAGES:
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Check if verification tag already present
    if 'name="google-site-verification"' not in content:
        # Place right after <meta name="robots" content="index, follow"> or after <meta name="viewport" ...>
        if '<meta name="robots" content="index, follow">' in content:
            content = content.replace(
                '<meta name="robots" content="index, follow">',
                '<meta name="robots" content="index, follow">\n' + GSC_META_TAG
            )
        elif '</head>' in content:
            content = content.replace('</head>', GSC_META_TAG + '\n</head>')
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✓ Added Google verification tag to {os.path.basename(filepath)}")
    else:
        print(f"- Already present in {os.path.basename(filepath)}")

# Generate IndexNow key for Bing
INDEXNOW_KEY = "ecocaregh7b9a2c4e8f1"
key_file_path = os.path.join(BASE_DIR, f"{INDEXNOW_KEY}.txt")
with open(key_file_path, "w", encoding="utf-8") as f:
    f.write(INDEXNOW_KEY + "\n")
print(f"✓ Created IndexNow key file: {INDEXNOW_KEY}.txt")


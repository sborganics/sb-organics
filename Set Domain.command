#!/bin/bash
# Double-click to set the live domain for all the OG / SEO URLs in index.html.
# Run this once after you know your live URL (Netlify, your real domain, etc.)

cd "$(dirname "$0")"
python3 set_domain.py
echo ""
read -p "Press Enter to close..."

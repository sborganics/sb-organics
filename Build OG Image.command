#!/bin/bash
# Double-click to rebuild the social-preview thumbnail at images/og-image.jpg
# (1200x630, hero photo + SB Organics wordmark).

cd "$(dirname "$0")"
echo ""
echo "======================================================"
echo "  SB Organics — building OG / social thumbnail"
echo "======================================================"
echo ""
python3 build_og_image.py
echo ""
read -p "Press Enter to close..."

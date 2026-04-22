#!/bin/bash
# Double-click to download a wide orchard photo to images/hero.jpg.
# Re-run anytime to swap it for a different one.

cd "$(dirname "$0")"
echo ""
echo "======================================================"
echo "  SB Organics — fetching hero image"
echo "======================================================"
echo ""
python3 fetch_hero.py
echo ""
read -p "Press Enter to close..."

#!/bin/bash
# Double-click this file to re-fetch plant photos from Wikipedia
# and re-compress them for the web. Safe to run anytime.

cd "$(dirname "$0")"
echo ""
echo "======================================================"
echo "  SB Organics — updating plant images"
echo "======================================================"
echo ""

# Make sure Pillow is installed (needed for the resizer)
python3 -c "import PIL" 2>/dev/null || {
  echo "Installing Pillow (one-time setup)..."
  pip3 install --user Pillow
  echo ""
}

echo "Step 1 of 2: fetching photos from Wikipedia..."
echo "------------------------------------------------------"
python3 fetch_real_images.py
echo ""
echo "Step 2 of 2: resizing and compressing for web..."
echo "------------------------------------------------------"
python3 resize_images.py
echo ""
echo "======================================================"
echo "  Done. You can close this window."
echo "======================================================"
echo ""
read -p "Press Enter to close..."

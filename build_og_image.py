#!/usr/bin/env python3
"""
Build a 1200x630 Open Graph / social-preview thumbnail from images/hero.jpg.

USAGE (from inside the SB ORGANICS folder):

    python3 build_og_image.py

Reads images/hero.jpg, center-crops to 1200x630 (the Facebook/LinkedIn/
Twitter recommended size), and saves the raw cropped image to
images/og-image.jpg. No text overlay — just the photo.
"""
import os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "images", "hero.jpg")
DEST = os.path.join(BASE, "images", "og-image.jpg")

OG_W, OG_H = 1200, 630

def main():
    try:
        from PIL import Image
    except ImportError:
        print("Installing Pillow (one-time)...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "Pillow"])
        from PIL import Image

    if not os.path.exists(SRC):
        print(f"ERROR: {SRC} not found. Run 'python3 fetch_hero.py' first "
              "or drop your own hero.jpg into the images folder.")
        sys.exit(1)

    im = Image.open(SRC).convert("RGB")

    # Cover-crop to 1200x630, center
    src_ratio = im.width / im.height
    dst_ratio = OG_W / OG_H
    if src_ratio > dst_ratio:
        new_h = im.height
        new_w = int(new_h * dst_ratio)
        x0 = (im.width - new_w) // 2
        im = im.crop((x0, 0, x0 + new_w, new_h))
    else:
        new_w = im.width
        new_h = int(new_w / dst_ratio)
        y0 = (im.height - new_h) // 2
        im = im.crop((0, y0, new_w, y0 + new_h))
    im = im.resize((OG_W, OG_H), Image.LANCZOS)

    im.save(DEST, "JPEG", quality=88, optimize=True, progressive=True)
    kb = os.path.getsize(DEST) // 1024
    print(f"Done. Wrote {DEST} ({kb} KB, {OG_W}x{OG_H}).")

if __name__ == "__main__":
    main()

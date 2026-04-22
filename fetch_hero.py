#!/usr/bin/env python3
"""
Download a wide, lush orchard/nursery photo from Wikimedia Commons
to images/hero.jpg, then downscale and compress for the web.

USAGE (from inside the SB ORGANICS folder):

    python3 fetch_hero.py

You can re-run to swap in a different photo — it just overwrites
images/hero.jpg. To use your OWN photo instead, skip this script
and drop any wide landscape image in at images/hero.jpg.
"""
import os, sys, urllib.request, ssl

BASE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(BASE, "images", "hero.jpg")
os.makedirs(os.path.dirname(DEST), exist_ok=True)

# Curated orchard/citrus-grove candidates from Wikimedia Commons.
# Direct upload.wikimedia.org URLs (CC-BY-SA / public domain).
# We try each in order until one downloads cleanly.
CANDIDATES = [
    "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Orange_grove_near_Shamouti_Orange_being_boxed_in_1941.jpg/2560px-Orange_grove_near_Shamouti_Orange_being_boxed_in_1941.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/46/Orchard_in_Idanha-a-Nova.jpg/2560px-Orchard_in_Idanha-a-Nova.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Apple_orchard_with_trees_and_fruits.jpg/2560px-Apple_orchard_with_trees_and_fruits.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e6/Olive_trees_near_Kalamata.jpg/2560px-Olive_trees_near_Kalamata.jpg",
]

HEADERS = {"User-Agent": "SBOrganics-CatalogBuild/1.0 (hello@sborganics.com)"}

def fetch(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, context=ssl.create_default_context(), timeout=30) as r:
        return r.read()

def main():
    try:
        from PIL import Image
    except ImportError:
        print("Installing Pillow (one-time)...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "Pillow"])
        from PIL import Image

    data = None
    for url in CANDIDATES:
        try:
            print(f"Trying {url.split('/')[-1][:60]}...")
            data = fetch(url)
            break
        except Exception as e:
            print(f"  -> failed: {e}")
    if not data:
        print("Could not reach any candidate. Check your network and try again.")
        sys.exit(1)

    tmp = DEST + ".raw"
    with open(tmp, "wb") as f:
        f.write(data)

    im = Image.open(tmp).convert("RGB")
    # Target a wide hero: max width 2000, quality 82
    MAX_W = 2000
    if im.width > MAX_W:
        h = int(im.height * MAX_W / im.width)
        im = im.resize((MAX_W, h), Image.LANCZOS)
    im.save(DEST, "JPEG", quality=82, optimize=True, progressive=True)
    os.remove(tmp)

    size_kb = os.path.getsize(DEST) // 1024
    print(f"\nDone. Hero image saved to images/hero.jpg ({size_kb} KB).")
    print("Refresh your site to see it.")

if __name__ == "__main__":
    main()

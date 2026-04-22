#!/usr/bin/env python3
"""
Resize and compress every image in ./images to web-friendly size.

USAGE (from inside the SB ORGANICS folder):

    pip3 install Pillow
    python3 resize_images.py

What it does:
  - Walks every file in ./images (skips .svg placeholders)
  - Resizes the long edge to MAX_WIDTH pixels (default 1200)
  - Re-saves as optimized JPG at QUALITY (default 82)
  - Replaces the original file and updates products.json to use .jpg
  - Reports before/after size for each

Typical savings: 80–95%. A 16 MB Wikipedia photo becomes ~200–400 KB
with no visible loss on product cards.
"""
import json, os, sys

MAX_WIDTH = 1200
QUALITY = 82

BASE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE, "images")
PRODUCTS = os.path.join(BASE, "products.json")

try:
    from PIL import Image
except ImportError:
    print("ERROR: Pillow is not installed. Run this first:\n\n    pip3 install Pillow\n")
    sys.exit(1)

def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.0f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"

def process(path):
    orig_size = os.path.getsize(path)
    try:
        im = Image.open(path)
        im.load()
    except Exception as e:
        return None, f"skip (can't open: {e})"

    # Convert to RGB (handles PNG transparency, CMYK, etc.)
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        if im.mode == "P":
            im = im.convert("RGBA")
        bg.paste(im, mask=im.split()[-1] if im.mode in ("RGBA", "LA") else None)
        im = bg
    elif im.mode != "RGB":
        im = im.convert("RGB")

    # Resize if needed
    w, h = im.size
    if max(w, h) > MAX_WIDTH:
        if w >= h:
            new_w = MAX_WIDTH
            new_h = int(h * MAX_WIDTH / w)
        else:
            new_h = MAX_WIDTH
            new_w = int(w * MAX_WIDTH / h)
        im = im.resize((new_w, new_h), Image.LANCZOS)

    # Write to .jpg next to original
    base, _ = os.path.splitext(path)
    new_path = base + ".jpg"
    im.save(new_path, "JPEG", quality=QUALITY, optimize=True, progressive=True)

    # Remove original if it was a different extension (e.g. .png, .webp)
    if new_path != path:
        os.remove(path)

    new_size = os.path.getsize(new_path)
    return new_path, f"{human(orig_size)} -> {human(new_size)}"

def main():
    if not os.path.isdir(IMG_DIR):
        print("ERROR: no 'images' folder found next to this script.")
        sys.exit(1)

    # Load products.json so we can update image paths
    products = None
    if os.path.exists(PRODUCTS):
        with open(PRODUCTS) as f:
            products = json.load(f)

    total_before = total_after = 0
    for name in sorted(os.listdir(IMG_DIR)):
        if name.startswith("."):
            continue
        if name.lower().endswith(".svg"):
            continue  # leave placeholder SVGs alone
        path = os.path.join(IMG_DIR, name)
        if not os.path.isfile(path):
            continue
        before = os.path.getsize(path)
        new_path, msg = process(path)
        if new_path is None:
            print(f"[skip] {name}  ({msg})")
            continue
        after = os.path.getsize(new_path)
        total_before += before
        total_after += after
        print(f"[ok]   {os.path.basename(new_path)}  {msg}")

        # If the extension changed, update products.json
        if products and os.path.basename(new_path) != name:
            old_rel = f"images/{name}"
            new_rel = f"images/{os.path.basename(new_path)}"
            for p in products:
                if p.get("image") == old_rel:
                    p["image"] = new_rel

    if products is not None:
        with open(PRODUCTS, "w") as f:
            json.dump(products, f, indent=2, ensure_ascii=False)

    if total_before:
        saved = total_before - total_after
        pct = 100 * saved / total_before
        print(f"\nDone. {human(total_before)} -> {human(total_after)}  "
              f"(saved {human(saved)}, {pct:.0f}%).")

if __name__ == "__main__":
    main()

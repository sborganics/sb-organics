#!/usr/bin/env python3
"""
Replace the SVG placeholders in /images with real species photos from
Wikipedia and Wikimedia Commons.

Why a separate script: the cloud sandbox where this site was built has
its outbound network locked down to an allowlist that excludes Wikipedia
and Unsplash, so real-image fetching has to happen on your machine.

USAGE (from inside the SB ORGANICS folder):

    python3 fetch_real_images.py

What it does:
  - Reads products.json
  - For each plant, queries Wikipedia by botanical name, then by common name,
    falling back to a Wikimedia Commons file search.
  - Downloads the first usable JPG/PNG to images/<id>.<ext>
  - Updates products.json so the "image" field points at the new file.
  - Writes IMAGE-CREDITS.md with attribution links (Wikipedia/Commons
    images are mostly CC-BY or CC-BY-SA — credit is required).

You can re-run anytime. Plants it can't find keep their SVG placeholder.
"""
import json, os, time, urllib.parse, urllib.request, ssl

BASE = os.path.dirname(os.path.abspath(__file__))
PRODUCTS = os.path.join(BASE, "products.json")
IMG_DIR = os.path.join(BASE, "images")
CREDITS = os.path.join(BASE, "IMAGE-CREDITS.md")

os.makedirs(IMG_DIR, exist_ok=True)
ctx = ssl.create_default_context()
HEADERS = {"User-Agent": "SBOrganics-CatalogBuild/1.0 (hello@sborganics.com)"}

def http_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, context=ctx, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

def http_bytes(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
        return r.read()

def wiki_summary(title):
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(title)}"
    try:
        d = http_json(url)
        if d.get("type") == "disambiguation":
            return None, None
        img = d.get("originalimage", {}).get("source") or d.get("thumbnail", {}).get("source")
        page = d.get("content_urls", {}).get("desktop", {}).get("page")
        return img, page
    except Exception:
        return None, None

def commons_search(query):
    url = ("https://commons.wikimedia.org/w/api.php?action=query&format=json"
           "&generator=search&gsrnamespace=6&gsrlimit=1"
           "&prop=imageinfo&iiprop=url"
           f"&gsrsearch={urllib.parse.quote(query + ' filetype:bitmap')}")
    try:
        d = http_json(url)
        for _, p in d.get("query", {}).get("pages", {}).items():
            ii = p.get("imageinfo", [])
            if ii:
                return ii[0].get("url"), ii[0].get("descriptionurl")
    except Exception:
        pass
    return None, None

def find_image(plant):
    bot = plant.get("botanical", "")
    bot_clean = bot.split("'")[0].replace("×", "").strip()
    queries = [("wiki", bot_clean), ("wiki", bot), ("wiki", plant["name"]),
               ("commons", bot_clean or plant["name"]), ("commons", plant["name"])]
    for kind, q in queries:
        if not q:
            continue
        img, page = (wiki_summary(q) if kind == "wiki" else commons_search(q))
        if img and not img.lower().endswith(".svg"):
            return img, page
    return None, None

def main():
    with open(PRODUCTS) as f:
        products = json.load(f)
    creds = ["# Image Credits\n",
             "Real photos sourced from Wikipedia and Wikimedia Commons. Most are licensed CC-BY or CC-BY-SA — please retain attribution. Replace with SB Organics' own farm photos as your library grows.\n",
             "| Plant | Source |", "|---|---|"]
    ok = miss = 0
    for p in products:
        pid = p["id"]
        url, page = find_image(p)
        if not url:
            print(f"[miss] {pid}")
            miss += 1
            continue
        ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
        if ext not in (".jpg", ".jpeg", ".png", ".webp"):
            ext = ".jpg"
        dest = os.path.join(IMG_DIR, f"{pid}{ext}")
        try:
            data = http_bytes(url)
            with open(dest, "wb") as f:
                f.write(data)
            p["image"] = f"images/{pid}{ext}"
            creds.append(f"| {p['name']} | {page or url} |")
            ok += 1
            print(f"[ok]   {pid}  ({len(data)//1024} KB)")
        except Exception as e:
            print(f"[fail] {pid}: {e}")
            miss += 1
        time.sleep(0.3)
    with open(PRODUCTS, "w") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    with open(CREDITS, "w") as f:
        f.write("\n".join(creds) + "\n")
    print(f"\nDone. {ok} fetched, {miss} kept their SVG placeholder.")

if __name__ == "__main__":
    main()

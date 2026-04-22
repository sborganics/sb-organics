#!/usr/bin/env python3
"""
Update every hardcoded URL in index.html to match your live site's domain.

Why this exists: Open Graph tags, canonical links, and JSON-LD all need
ABSOLUTE URLs pointing at wherever the site actually lives on the public
internet. Facebook, LinkedIn, iMessage, Slack, etc. crawl the HTML and
fetch `og:image` from whatever URL is written in the tag — so if your
real URL is `sborganics.netlify.app` but the tag says `sborganics.com`,
the preview breaks.

USAGE (from inside the SB ORGANICS folder):

    python3 set_domain.py

It will prompt for your domain, then rewrite:
  - <link rel="canonical">
  - og:url, og:image, og:image:secure_url
  - twitter:image
  - JSON-LD: url, image, @id

Re-run anytime you change hosts.
"""
import os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(BASE, "index.html")

def normalize(url):
    url = url.strip().rstrip("/")
    if not url:
        return None
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url

def main():
    if not os.path.exists(HTML):
        print(f"ERROR: {HTML} not found.")
        sys.exit(1)

    print("")
    print("======================================================")
    print("  SB Organics — set your live site domain")
    print("======================================================")
    print("")
    print("Enter the URL where your site is live.")
    print("Examples:")
    print("  sborganics.com")
    print("  sborganics.netlify.app")
    print("  fluffy-cat-123.netlify.app")
    print("")
    entered = input("Your live URL: ").strip()
    new_url = normalize(entered)
    if not new_url:
        print("No URL entered. Aborting.")
        sys.exit(1)

    with open(HTML) as f:
        html = f.read()

    # Find whatever the current URL is (anything in og:url)
    m = re.search(r'<meta\s+property="og:url"\s+content="([^"]+)"', html)
    if not m:
        print("Could not find og:url in index.html. Aborting.")
        sys.exit(1)
    old_url = m.group(1).rstrip("/")

    if old_url == new_url:
        print(f"Already set to {new_url}. Nothing to do.")
        return

    print(f"\nReplacing:  {old_url}")
    print(f"With:       {new_url}\n")

    # Replace ALL occurrences of the old base URL (covers og tags, canonical,
    # JSON-LD url, image, @id, etc.)
    new_html = html.replace(old_url, new_url)

    # Safety: make sure we actually changed something
    if new_html == html:
        print("No replacements made. Aborting.")
        sys.exit(1)

    with open(HTML, "w") as f:
        f.write(new_html)

    changes = html.count(old_url)
    print(f"Done. Rewrote {changes} URL reference(s) in index.html.")
    print("")
    print("NEXT STEPS:")
    print(f"  1. Re-deploy (drag folder onto Netlify Drop, or push your host).")
    print(f"  2. Open {new_url}/images/og-image.jpg in a browser to")
    print(f"     confirm the thumbnail is actually there.")
    print(f"  3. Paste {new_url} into:")
    print(f"       https://developers.facebook.com/tools/debug/")
    print(f"     and click 'Scrape Again' twice (Facebook caches old results).")
    print(f"  4. Same URL into https://www.linkedin.com/post-inspector/")
    print(f"     to prime LinkedIn's cache.")
    print(f"  5. Paste the URL into a fresh text message / Slack DM and the")
    print(f"     thumbnail should appear.")
    print("")

if __name__ == "__main__":
    main()

# SB Organics — One-Page Nursery Site

A single-page site for SB Organics. Catalog filters and sorts dynamically. Every product CTA routes to the contact form with the plant pre-filled.

## Files
- `index.html` — markup and page structure
- `styles.css` — all styles (earthy green / cream palette)
- `script.js` — catalog rendering, filtering, sorting, search, and form handling
- `products.json` — the entire plant inventory (edit this to add/remove/update)

## Running locally
Because the page loads `products.json` via `fetch`, open it through a local server (not `file://`):

```bash
cd "SB ORGANICS"
python3 -m http.server 8000
# then open http://localhost:8000
```

Any static host works: Netlify, Vercel, Cloudflare Pages, S3, GitHub Pages, or a plain web server.

## Images

Every plant has an entry in `images/` — currently filled with on-brand SVG placeholders (color-coded by category, plant name on each). To replace them with real species photos from Wikipedia/Wikimedia Commons:

```bash
python3 fetch_real_images.py
```

This walks every plant in `products.json`, downloads a species photo, saves it to `images/<id>.jpg` (or `.png`), updates the JSON, and writes `IMAGE-CREDITS.md` with attributions. Wikipedia photos are mostly CC-BY-SA — keep the credits file alongside the site. When you have your own farm photos, drop them into `images/` with the same filename and they'll override the Wikipedia ones.

## Editing products
Open `products.json`. Each entry:

```json
{
  "id": "unique-slug",
  "name": "Meyer Lemon",
  "botanical": "Citrus × meyeri",
  "category": "Citrus",
  "size": "15 gal",
  "availability": "In Stock",
  "image": "https://...",
  "description": "Short sales line."
}
```

- Categories are derived automatically from the `category` field — add a new category value and it appears in the filter pills.
- `availability` values other than `"In Stock"` display in the accent color (e.g., `"Limited"`, `"Coming Soon"`).
- Replace the Unsplash URLs with your own image URLs or a local `/images/meyer-lemon.jpg` path.

## Wiring up the form
Right now the form submission is a stub — it logs to the console and shows a success message.

To connect it to a real handler, open `script.js` and replace the submit handler body. Quick options:

**Formspree** — replace the form tag in `index.html`:
```html
<form id="contact-form" action="https://formspree.io/f/YOUR_ID" method="POST">
```
And remove the `e.preventDefault()` line in `script.js` (or keep the AJAX version and `fetch()` to the Formspree endpoint).

**Netlify Forms** — add `netlify` attribute:
```html
<form id="contact-form" name="quote-request" netlify>
```
Deploy to Netlify and submissions appear in the dashboard.

**Custom endpoint** — in `script.js`, inside the submit handler, replace the stub with:
```js
await fetch('/api/quote', { method: 'POST', body: new FormData(e.target) });
```

## Customizing
- **Colors** live in CSS variables at the top of `styles.css` (`--green-900`, `--cream`, etc.).
- **Fonts** are loaded from Google Fonts (Fraunces + Inter). Swap in the `<link>` tag in `index.html`.
- **Hero background** is a CSS gradient. To use a real photo, add a `background-image: url(...)` to `.hero::before`.
- **Contact details** (phone, address) — search `index.html` for `(Add phone)` and `(Add address)`.

## Design notes
- Structure inspired by rental-catalog layouts (sticky dark header, category filters, tile grid). Visuals leaned toward an earthy, regenerative palette rather than a dark/industrial one.
- Fully responsive, keyboard accessible, semantic HTML, lazy-loaded images.
- No frameworks, no build step. Drop it on any host.

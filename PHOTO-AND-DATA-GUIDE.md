# SB Organics — Photo & Data Guide

Hey! This is the simple guide for getting your real plant photos and info onto the website. No tech knowledge required. Everything below is designed so you can hand it to anyone on the farm and they'll know what to do.

---

## The big picture

Every plant on the website has **two pieces**:

1. **A row of info** (name, size, price, etc.) — lives in a spreadsheet
2. **A photo** — one clean picture per plant

That's it. Fill out a row + drop in a photo, and it shows up on the site.

---

## Part 1 — The photo

### What we need for each plant

One clear, well-lit photo per plant, saved as a JPG or PNG.

### Photo checklist (walk to the plant with a phone and follow this list)

- [ ] **Whole plant in frame** — include the container and the crown of the plant, with a little space around the edges.
- [ ] **Good light** — shoot in the morning or late afternoon. Avoid harsh midday shadows and direct flash.
- [ ] **Plain-ish background** — a solid wall, sky, or clean row of same-colored pots behind the subject. Avoid clutter, hoses, signs, or other plants competing for attention.
- [ ] **Landscape orientation** (wider than tall) — the website crops square-ish, so wide works best.
- [ ] **In focus and upright** — hold the phone steady, plant should be straight up.
- [ ] **Healthy looking** — clean foliage, no wilted leaves, no labels or tags in the shot.
- [ ] **Tap on the plant to focus** before taking the shot.

### File specs (phone defaults are fine)

- **Format:** JPG or PNG
- **Size:** at least 1200 pixels on the long side (any modern phone does this by default)
- **File size:** under 3 MB each is ideal — the site works faster
- **Color:** natural — no heavy filters, no black-and-white

### Naming your photo files

Name each photo after the plant so we know which row it goes with. All lowercase, hyphens instead of spaces, no punctuation.

| Plant | Photo filename |
|---|---|
| Meyer Lemon | `meyer-lemon.jpg` |
| Washington Navel Orange | `washington-navel-orange.jpg` |
| 24" Hass Avocado | `hass-avocado.jpg` |
| Japanese Maple 'Bloodgood' | `japanese-maple-bloodgood.jpg` |

If you have multiple sizes of the same plant, add the size:
- `meyer-lemon-15gal.jpg`
- `meyer-lemon-24box.jpg`

### Where to put photos

Drop all photos into a single folder called **`images`** inside the SB Organics website folder. Every photo lives in one place, flat, no sub-folders needed.

---

## Part 2 — The data

For each plant, we need the following info. The easiest way is a spreadsheet (Google Sheets or Excel). One row per plant.

### The columns (copy this header row into a new sheet)

| Column | What goes in it | Example | Required? |
|---|---|---|---|
| **id** | short nickname, lowercase, hyphens only | `meyer-lemon` | Yes |
| **name** | what customers call it | `Improved Meyer Lemon` | Yes |
| **botanical** | the Latin name (italicized on the site automatically) | `Citrus × meyeri 'Improved'` | Yes |
| **category** | one of your standard categories | `Citrus` | Yes |
| **size** | container size | `15 gal` or `24" box` | Yes |
| **availability** | `In Stock`, `Limited`, or `Coming Soon` | `In Stock` | Yes |
| **image** | filename from Part 1 | `images/meyer-lemon.jpg` | Yes (or leave blank) |
| **description** | one or two sentences about the plant | `Fragrant, thin-skinned lemons. Prolific bearer, great in containers.` | Yes |
| **price** | optional — internal only, won't show publicly | `125` | Optional |
| **notes** | optional — anything for us, not shown publicly | `Rootstock: C35` | Optional |

### The categories we currently use

Keep these consistent so the filter pills on the site stay clean:

- Citrus
- Fruit Trees
- Shade Trees
- Ornamentals
- Palms
- Shrubs
- Succulents
- Natives

If you want to add a new category (like "Vines" or "Grasses"), just start using it — the website picks up new categories automatically.

### Description writing tips (1–2 sentences each)

Think of how you'd describe the plant to a customer at the farm in 10 seconds. Hit the highlights:

- What's special about it (flavor, color, shape, fragrance)
- Size or habit (tall and skinny? wide and mounding?)
- One growing note (drought tough? cold hardy? needs a pollinator?)

**Good examples:**
- "The benchmark avocado. Rich, nutty flesh and a long California harvest window."
- "Cold-hardy, nearly seedless mandarin. Loose-skinned, sweet, and early to ripen."
- "Silver foliage and sculptural form with none of the fruit mess or pollen allergens."

**Avoid:**
- Long paragraphs
- Anything copied from another nursery's website (legal issue)
- Over-promising ("guaranteed to thrive!")

---

## Part 3 — The simple workflow

Here's the whole process start to finish, one plant at a time:

1. Walk to the plant with your phone and a printed copy of the photo checklist.
2. Take the photo. Check it's in focus. Reshoot if not.
3. Back at the computer, rename the photo file using the naming rule.
4. Drop the photo into the `images` folder.
5. Open the spreadsheet and fill in one row for that plant.
6. When you've done a batch, save and send the spreadsheet + images folder to whoever runs the website.

That person converts the spreadsheet into the website format and it goes live.

---

## Part 4 — Quick-start spreadsheet template

Copy the block below into Google Sheets or Excel. Row 1 is the header, rows 2–4 are examples — replace them with your real plants.

```
id,name,botanical,category,size,availability,image,description,price,notes
meyer-lemon,Improved Meyer Lemon,Citrus × meyeri 'Improved',Citrus,15 gal,In Stock,images/meyer-lemon.jpg,"Fragrant, thin-skinned lemons. Prolific bearer, great in containers or in the ground.",125,Rootstock C35
hass-avocado,Hass Avocado,Persea americana 'Hass',Fruit Trees,24" box,In Stock,images/hass-avocado.jpg,"The benchmark avocado. Rich, nutty flesh and a long California harvest window.",285,
coast-live-oak,Coast Live Oak,Quercus agrifolia,Shade Trees,36" box,In Stock,images/coast-live-oak.jpg,"California's defining evergreen oak. Broad canopy, heat and drought resilient.",650,Field grown 2023
```

Save as CSV (comma-separated) when ready to send.

---

## Part 5 — FAQ

**Do I need to photograph every single plant individually?**
One photo per variety-and-size combo is enough. If you have 30 Meyer Lemons in 15-gallon pots, one good photo of one of them covers them all.

**What if the plant is out of stock?**
Set availability to `Coming Soon` and leave it on the site — customers still see it and can request a quote. Or remove the row entirely if it won't be back.

**What if I don't have a photo yet?**
Leave the `image` field blank. The site will show a nice green placeholder with the category name until you add one. You can always come back later and fill it in.

**Can I use a photo of the plant I found online?**
No. Other nurseries and stock sites own the rights to their images — using them is a real legal risk. Always use photos taken on the farm. Phone photos are fine — they're authentic and build trust.

**Can I take a video instead?**
Not for the product cards, but short videos are great for social and can be added as hero backgrounds later. Save them separately.

**How often should I update?**
Whenever inventory changes. Even a quick pass once a month to update `availability` keeps the site feeling fresh and accurate.

---

## Part 6 — Checklist to hand to the photo-taker

Print this and clip it to a board. One loop through these bullets per plant:

**Before the shot:**
- [ ] Plant looks clean and healthy (pull weeds, remove tags, tidy mulch)
- [ ] Background is uncluttered
- [ ] Camera lens is clean
- [ ] Phone set to landscape / wide

**Taking the shot:**
- [ ] Whole plant in frame with a bit of space around it
- [ ] Tap screen on the plant to focus
- [ ] Hold still, breathe out, tap the shutter
- [ ] Review — in focus? good light? reshoot if not.

**After the shot:**
- [ ] Rename file using the naming rule
- [ ] Drop into the `images` folder
- [ ] Tick this plant off the inventory list

Done. On to the next one.

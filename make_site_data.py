"""Builds site-data.js for the frontend.
 1. Scans img/ for photos named like  hawa-mahal-1.jpg, amber-palace-amer-fort-2.png ...
    (place name in lowercase with dashes, then -number), converts them to compressed .webp
    and fills window.JM_PHOTOS.
 2. Reads data/phones.csv (name,phone) and fills window.JM_PHONE so the Call buttons dial directly.
Usage:  python tools/make_site_data.py
"""
import csv, json, os, re
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG, OUT = os.path.join(ROOT, "img"), os.path.join(ROOT, "site-data.js")
PLACES = re.findall(r"\n([^|\n]+)\|(?:Forts|Viewpoints|Gardens|Rooftops|Culture)[^|]*\|", open(os.path.join(ROOT, "index.html"), encoding="utf-8").read())
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
by_slug = {slug(p): p.strip() for p in PLACES}

photos = {}
if os.path.isdir(IMG):
    for f in sorted(os.listdir(IMG)):
        m = re.match(r"(.+)-(\d)\.(jpe?g|png|webp)$", f, re.I)
        if not m or m.group(1) not in by_slug:
            if m: print("No matching place for", f)
            continue
        src, dst = os.path.join(IMG, f), os.path.join(IMG, f"{m.group(1)}-{m.group(2)}.webp")
        if not f.lower().endswith(".webp"):
            im = Image.open(src).convert("RGB"); im.thumbnail((1400, 1000)); im.save(dst, "WEBP", quality=78)
        photos.setdefault(by_slug[m.group(1)], []).append(f"img/{m.group(1)}-{m.group(2)}.webp")

phones = {}
pf = os.path.join(ROOT, "data", "phones.csv")
if os.path.exists(pf):
    for row in csv.reader(open(pf, encoding="utf-8")):
        if row and not row[0].startswith("#") and len(row) >= 2 and row[1].strip().startswith("+"):
            phones[row[0].strip()] = row[1].strip()

open(OUT, "w", encoding="utf-8").write(f"window.JM_PHOTOS={json.dumps(photos, indent=1)};\nwindow.JM_PHONE={json.dumps(phones, indent=1)};\n")
print(f"{len(photos)} places with photos, {len(phones)} phone numbers -> site-data.js")
print("Expected photo names:", ", ".join(sorted(by_slug)[:5]), "...")

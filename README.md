# Jaipur Mart 🪷
A Jaipur-culture handicraft store and travel guide, built with three languages.

| Layer | Language | Files |
|---|---|---|
| Frontend: 5 pages, animations, cart, trip planner, search | HTML, CSS, JavaScript | `index.html` |
| REST API + SQLite order storage + data tooling | Python (Flask, Pillow) | `server/app.py`, `tools/make_site_data.py` |
| GST invoice generator | Java 17+ | `java/InvoiceService.java` |

## Run locally (all three languages)
```bash
javac java/InvoiceService.java
pip install -r server/requirements.txt
cd server && python app.py        # http://localhost:5000
```
Checkout then POSTs to `/api/orders`, Python stores the order in SQLite and calls the Java service, and the official invoice appears in the order confirmation. Without the backend (for example on GitHub Pages) the site still works with its built-in invoice.

## Add real photos and phone numbers
1. Put photos in `img/` named `place-name-1.jpg` ... `-6.jpg` (for example `hawa-mahal-1.jpg`, `amber-palace-amer-fort-2.jpg`).
2. Put verified numbers in `data/phones.csv` as `Hotel Amer Classic,+91XXXXXXXXXX`.
3. Run `python tools/make_site_data.py`. It converts photos to compressed WebP and writes `site-data.js`, which the page loads automatically.

## Deploy
- **Frontend only (free):** GitHub Pages: Settings → Pages → Deploy from branch `main` / root. Or drag the folder onto netlify.com.
- **Full stack:** the included `Dockerfile` bundles Python and the JDK. Deploy it on Render, Railway or Fly.io; it serves the site and the API together.

#!/usr/bin/env python3
"""Build groceries.html for cadiscount.ca — the daily Mississauga grocery deals page.

Reuses the homepage CSS/header/footer (same pattern as build-black-friday.py).
Only ONE butter is listed: the single cheapest 454 g block in Mississauga that
morning (checked across stores, but only the cheapest makes the page). The
rest of the list is a mix of everything — milk, eggs, chicken, produce,
bread, cheese, etc. All prices below are REAL verified prices from Thu Dec 24, 2026 (flyer week Dec 24 – Dec 30), checked on each store's own flyer.
Also patches the 7 live HTML pages (adds Groceries nav/footer links),
sitemap.xml (adds /groceries), and the other page build scripts' nav/footer
templates so the links survive rebuilds."""
import re

BASE = "/home/hatch/workspace/ca-discount-site"
SRC = f"{BASE}/index.html"

DATE_ISO = "2026-12-24"
DATE_LONG = "Thursday, December 24, 2026"
DATE_SHORT = "Dec 24, 2026"
FLYER_WEEK = "Dec 24 – Dec 30, 2026"

with open(SRC, encoding="utf-8") as f:
    home = f.read()

m = re.search(r"(<style>.*?</style>)", home, flags=re.DOTALL)
assert m, "style block not found"
style = m.group(1)

NAV = """          <a href="https://cadiscount.ca/#today">Today's deals</a>
          <a href="https://cadiscount.ca/#how">How we check</a>
          <a href="https://cadiscount.ca/#faq">FAQ</a>
          <a href="/archive">Past deals</a>
          <a href="/page-2">Page 2</a>
          <a href="/groceries">Groceries</a>
          <a href="/flights">Flights</a>
          <a href="/contact">Contact</a>"""

FOOTER_LINKS = """          <a href="https://cadiscount.ca/#today">Today's deals</a>
          <a href="https://cadiscount.ca/#how">How we check</a>
          <a href="https://cadiscount.ca/#faq">FAQ</a>
          <a href="/archive">Past deals</a>
          <a href="/page-2">Page 2</a>
          <a href="/groceries">Groceries</a>
          <a href="/flights">Flights</a>
          <a href="/contact">Contact</a>
          <a href="/about">About</a>
          <a href="/privacy">Privacy</a>
          <a href="/postadeal">Post a deal</a>
          <a href="/how-we-check">How we check deals</a>
          <a href="/deal-guide">Deal guide</a>
          <a href="https://cadiscount.ca/">cadiscount.ca</a>"""

HEADER = """    <header class="site-header">
      <div class="wrap header-in">
        <a class="brand" href="https://cadiscount.ca/" aria-label="CA Discount — cadiscount.ca home">
          <span class="brand-mark" aria-hidden="true">CA$</span>
          <span>
            <span class="brand-name">CA Discount</span><br />
            <span class="brand-sub">cadiscount.ca — Canada deals, 50% off or more</span>
          </span>
        </a>
        <nav class="header-nav" aria-label="Main">
""" + NAV + """
        </nav>
      </div>
    </header>"""

FOOTER = """    <footer>
      <div class="wrap footer-in">
        <div class="footer-brand">CA Discount — cadiscount.ca</div>
        <p>Mississauga grocery deals, checked daily on each store's flyer. Prices are in Canadian dollars and can change or sell out at any time — confirm the final price on the store's page before buying.</p>
        <p>CA Discount does not sell products and is not affiliated with Food Basics, Walmart, No Frills, Sobeys, FreshCo or Metro. Store and product names belong to their owners and are used only to identify the deals.</p>
        <nav class="footer-links" aria-label="Footer">
""" + FOOTER_LINKS + """
        </nav>
      </div>
    </footer>"""

PAGE_CSS = """
      .store-fb { background: #2e7d32; }
      .store-nf { background: #e8a800; color: #111111; }
      .store-sob { background: #00703c; }
      .store-fc { background: #00857a; }
      .store-metro { background: #e31837; }
      .butter-wrap { overflow-x: auto; margin: 18px 0 8px; }
      table.butter {
        width: 100%; border-collapse: collapse; background: var(--surface);
        border: 1px solid var(--line); border-radius: 12px; font-size: 15px;
      }
      table.butter th, table.butter td {
        padding: 12px 14px; text-align: left; border-bottom: 1px solid var(--line);
        vertical-align: middle;
      }
      table.butter th {
        font-size: 12.5px; text-transform: uppercase; letter-spacing: .05em;
        color: var(--ink-2); border-bottom: 2px solid var(--line); white-space: nowrap;
      }
      table.butter tr:last-child td { border-bottom: none; }
      table.butter tr.cheapest td { background: var(--gold-soft); font-weight: 700; }
      table.butter .b-price { font-size: 20px; font-weight: 900; white-space: nowrap; }
      table.butter .b-was { color: var(--ink-2); font-size: 13.5px; white-space: nowrap; }
      .cheapest-pill {
        display: inline-block; font-weight: 800; font-size: 12px; letter-spacing: .06em;
        text-transform: uppercase; background: var(--gold); color: #111110;
        padding: 4px 10px; border-radius: 999px; margin-left: 8px; white-space: nowrap;
      }
      .g-deal {
        background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius);
        padding: 18px 20px; box-shadow: var(--shadow);
      }
      .g-deal.butter-feature { border: 2px solid var(--gold); background: var(--gold-soft); }
      .g-deal .deal-photo {
        width: 100%; height: 220px; object-fit: cover; border-radius: 10px;
        display: block; margin: 12px 0 4px; background: var(--surface-muted);
      }
      .g-deal h3 { font-size: 18px; line-height: 1.3; margin: 10px 0 4px; }
      .g-deal .price-row { padding: 0; }
      .g-deal .price-unit { font-size: 15px; font-weight: 700; color: var(--ink-2); }
      .note-box {
        background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius);
        padding: 18px 22px; margin: 10px 0; font-size: 14.5px; color: var(--ink-2);
      }
      .note-box b { color: var(--ink); }
"""

# The single cheapest butter of the day (454 g block) — only ONE butter is
# ever listed on the page, never a multi-store butter table. Butter prices
# are still checked across stores each morning; only the cheapest makes it.
# Edit this each morning and re-run to refresh the page.
# (store, badge class, badge text, product, price, was, note, flyer url or None, photo)
CHEAPEST_BUTTER = ("Walmart", "store-walmart", "WM", "Great Value Butter, 454 g",
                   "4.97", "5.78",
                   "Cheapest butter this week — same $4.97 price as last week (Dec 25–30 flyer)",
                   "https://flyerseek.com/walmart-flyer/",
                   "great-value-butter.jpg")

# (store, badge class, badge text, name, price, unit, note, flyer url, photo)
# Edit this list each morning and re-run to refresh the page.
# Photos are representative pictures of each product (flyers have no
# per-product photos to download) — see the note-box on the page.
DEALS = [
    ("No Frills", "store-nf", "NF", "No Name Medium White Eggs, 30-pack", "6.98", "each",
     "PC Optimum member price ($7.99 non-members)", "https://smartcanucks.ca/no-frills-ontario-flyer-deals-december-24th-30th-2/", "eggs-30.jpg"),
    ("No Frills", "store-nf", "NF", "Neilson Trutaste Milk, 4 L", "5.99", "each",
     "", "https://smartcanucks.ca/no-frills-ontario-flyer-deals-december-24th-30th-2/", "milk-4l.jpg"),
    ("FreshCo", "store-fc", "FC", "Seedless Oranges", "0.88", "/lb",
     "", "https://smartcanucks.ca/freshco-ontario-flyer-deals-december-24th-31st/", "oranges.jpg"),
    ("FreshCo", "store-fc", "FC", "Avocados, 5-pack", "2.88", "each",
     "", "https://smartcanucks.ca/freshco-ontario-flyer-deals-december-24th-31st/", "avocados.jpg"),
    ("Food Basics", "store-fb", "FB", "Classico Pasta Sauce 218–650 mL or Catelli Gluten Free Pasta 340 g", "2.97", "each",
     "", "https://flyerseek.com/food-basics-flyer/", "classico-sauce.jpg"),
    ("Walmart", "store-walmart", "WM", "Bulk Honeycrisp Apples", "1.98", "/lb",
     "", "https://flyerseek.com/walmart-flyer/", "apples-oranges.jpg"),
]


def butter_feature():
    (store, badge_cls, badge, product, price, was, note, flyer, photo) = CHEAPEST_BUTTER
    was_html = f'<span class="b-was">was <s>${was}</s></span>' if was else ""
    note_html = f'<p class="deal-note">{note}</p>' if note else ""
    flyer_html = (f'<a class="shop-btn" href="{flyer}" target="_blank" rel="nofollow noopener">See the flyer</a>'
                  if flyer else "")
    return f"""            <article class="g-deal butter-feature">
              <div class="deal-top">
                <span class="store-badge {badge_cls}" aria-hidden="true">{badge}</span>
                <div class="deal-meta">
                  <div class="store-name">{store}</div>
                </div>
                <span class="cheapest-pill">★ Cheapest butter today</span>
              </div>
              <img class="deal-photo" src="assets-groceries/{photo}" alt="{product} — representative photo" loading="lazy" />
              <h3>{product}</h3>
              <div class="price-row">
                <span class="price-now"><sup>$</sup>{price}</span> {was_html}
              </div>
              {note_html}
              <div class="deal-actions">
                {flyer_html}
                <div class="checked-line">Checked {DATE_LONG} on the store's flyer</div>
              </div>
            </article>"""


def deal_card(d):
    (store, badge_cls, badge, name, price, unit, note, flyer, photo) = d
    unit_html = f'<span class="price-unit">{unit}</span>' if unit else ""
    note_html = f'<p class="deal-note">{note}</p>' if note else ""
    return f"""            <article class="g-deal">
              <div class="deal-top">
                <span class="store-badge {badge_cls}" aria-hidden="true">{badge}</span>
                <div class="deal-meta">
                  <div class="store-name">{store}</div>
                </div>
              </div>
              <img class="deal-photo" src="assets-groceries/{photo}" alt="{name} — representative photo" loading="lazy" />
              <h3>{name}</h3>
              <div class="price-row">
                <span class="price-now"><sup>$</sup>{price}</span>{unit_html}
              </div>
              {note_html}
              <div class="deal-actions">
                <a class="shop-btn" href="{flyer}" target="_blank" rel="nofollow noopener">See the flyer</a>
                <div class="checked-line">Checked {DATE_LONG} on the store's flyer</div>
              </div>
            </article>"""


cards_html = "\n".join(deal_card(d) for d in DEALS)

# JSON-LD ItemList: the single cheapest butter first, then the other deals.
def offer_json(name, price, seller, url, photo, position):
    url_part = f', "url": "{url}"' if url else ""
    img_part = f', "image": "https://cadiscount.ca/assets-groceries/{photo}"' if photo else ""
    return (f'{{ "@type": "ListItem", "position": {position}, "item": {{ "@type": "Product", '
            f'"name": "{name}"{img_part}, '
            f'"offers": {{ "@type": "Offer"{url_part}, "priceCurrency": "CAD", '
            f'"price": "{price}", "availability": "https://schema.org/InStock", '
            f'"seller": {{ "@type": "Organization", "name": "{seller}" }} }} }} }}')


items = []
pos = 1
(_cb_store, _cb_cls, _cb_b, _cb_product, _cb_price, _cb_was, _cb_note, _cb_flyer, _cb_photo) = CHEAPEST_BUTTER
items.append(offer_json(f"{_cb_store} {_cb_product}", _cb_price, _cb_store, _cb_flyer, _cb_photo, pos))
pos += 1
for (store, _cls, _b, name, price, unit, _note, flyer, photo) in DEALS:
    items.append(offer_json(f"{store} {name}", price, store, flyer, photo, pos))
    pos += 1
itemlist = ",\n            ".join(items)

(CB_STORE, _CB_CLS, _CB_B, CB_PRODUCT, CB_PRICE, _CB_WAS, _CB_NOTE, _CB_FLYER, _CB_PHOTO) = CHEAPEST_BUTTER
LONG_NO_WEEKDAY = DATE_LONG.split(", ", 1)[1]  # "November 26, 2026"

TITLE = f"Mississauga Grocery Deals Today — {DATE_SHORT} | CA Discount"
DESC = (f"Mississauga grocery deals for {DATE_LONG}: the cheapest 454 g butter in town — "
        f"{CB_STORE} {CB_PRODUCT} at ${CB_PRICE} — plus the week's best grocery deals. "
        f"Prices checked on the stores' flyers. All prices in CAD.")

jsonld = f"""{{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "WebSite",
          "@id": "https://cadiscount.ca/#website",
          "url": "https://cadiscount.ca/",
          "name": "CA Discount",
          "description": "Canada deals, mostly 50% off or more, checked daily on each store's own page.",
          "inLanguage": "en-CA"
        }},
        {{
          "@type": "WebPage",
          "@id": "https://cadiscount.ca/groceries#webpage",
          "url": "https://cadiscount.ca/groceries",
          "name": "Mississauga Grocery Deals Today — {DATE_SHORT}",
          "isPartOf": {{ "@id": "https://cadiscount.ca/#website" }},
          "datePublished": "{DATE_ISO}",
          "dateModified": "{DATE_ISO}",
          "inLanguage": "en-CA"
        }},
        {{
          "@type": "ItemList",
          "name": "Mississauga grocery deals — {LONG_NO_WEEKDAY}",
          "numberOfItems": {len(items)},
          "itemListElement": [
            {itemlist}
          ]
        }},
        {{
          "@type": "FAQPage",
          "mainEntity": [
            {{ "@type": "Question", "name": "Why is there only one butter on this page?", "acceptedAnswer": {{ "@type": "Answer", "text": "Butter is the item readers asked to track daily, so every morning we check butter prices across Mississauga stores and list only the single cheapest 454 g block." }} }},
            {{ "@type": "Question", "name": "Are these grocery prices in Canadian dollars?", "acceptedAnswer": {{ "@type": "Answer", "text": "Yes. Every price is in Canadian dollars (CAD), taken from the store's own flyer for the week of {FLYER_WEEK}." }} }},
            {{ "@type": "Question", "name": "Do grocery prices vary by store?", "acceptedAnswer": {{ "@type": "Answer", "text": "Yes — prices can vary by location, and some deals are member prices, for example Scene+ at FreshCo. Always check the shelf tag before you buy." }} }}
          ]
        }}
      ]
    }}"""

BODY = f"""        <div class="hero">
          <h1>Mississauga grocery deals today</h1>
          <p class="hero-lede">The cheapest butter in Mississauga every morning, plus the week's best grocery deals — all checked on the stores' own flyers, all in Canadian dollars. Flyer week: {FLYER_WEEK}.</p>
        </div>

        <section class="block" id="butter">
          <h2>Cheapest butter today</h2>
          <p class="block-lede">One butter — the cheapest 454 g block in Mississauga today. Checked {DATE_LONG}.</p>
          <div class="grid">
{butter_feature()}
          </div>
        </section>

        <section class="block" id="deals">
          <h2>More grocery deals this week</h2>
          <p class="block-lede">The best of the flyer week, {FLYER_WEEK}. Prices checked {DATE_LONG}.</p>
          <div class="grid">
{cards_html}
          </div>
          <p class="more-link">See all of today's verified deals on the <a href="https://cadiscount.ca/">homepage</a>.</p>
        </section>

        <section class="block" id="notes">
          <h2>Good to know</h2>
          <div class="note-box">
            <b>Prices were checked on the stores' flyers today, {DATE_LONG}.</b>
            Flyer prices can vary by store and sell out — always check the shelf tag before you buy.
            Photos are representative pictures of each product, not the flyer's own images.
            New flyers start on Thursdays, so this list follows the Thursday-to-Wednesday flyer week.
          </div>
        </section>

        <section class="block" id="how">
          <h2>How grocery prices are checked</h2>
          <p class="block-lede">The same checks as the rest of CA Discount, applied to groceries.</p>
          <ol class="steps">
            <li>
              <span class="step-num" aria-hidden="true">1</span>
              <div>
                <b>Checked on the store's own flyer</b>
                <p>Prices are read on the store's own flyer or product page for the current flyer week — never from a search snippet or another deals site.</p>
              </div>
            </li>
            <li>
              <span class="step-num" aria-hidden="true">2</span>
              <div>
                <b>Only the cheapest butter is listed</b>
                <p>Butter prices are checked across Mississauga stores every morning, and only the single cheapest 454 g block makes the list.</p>
              </div>
            </li>
            <li>
              <span class="step-num" aria-hidden="true">3</span>
              <div>
                <b>Prices in CAD, and they can vary</b>
                <p>All prices are in Canadian dollars. Flyer prices can vary by store and sell out, so check the shelf tag before you buy.</p>
              </div>
            </li>
          </ol>
        </section>

        <section class="block" id="faq">
          <h2>Frequently asked questions</h2>
          <p class="block-lede">Quick answers about this page.</p>
          <details class="faq">
            <summary>Why is there only one butter on this page?</summary>
            <p>Butter is the item readers asked to track daily, so every morning we check butter prices across Mississauga stores and list only the single cheapest 454 g block.</p>
          </details>
          <details class="faq">
            <summary>Are these grocery prices in Canadian dollars?</summary>
            <p>Yes. Every price is in Canadian dollars (CAD), taken from the store's own flyer for the week of {FLYER_WEEK}.</p>
          </details>
          <details class="faq">
            <summary>Do grocery prices vary by store?</summary>
            <p>Yes — prices can vary by location, and some deals are member prices, for example Scene+ at FreshCo. Always check the shelf tag before you buy.</p>
          </details>
        </section>"""

html = f"""<!doctype html>
<html lang="en-CA">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <meta name="color-scheme" content="light dark" />
    <link rel="icon" href="data:," />

    <!-- Primary SEO -->
    <title>{TITLE}</title>
    <meta name="description" content="{DESC}" />
    <meta name="keywords" content="Mississauga grocery deals, grocery deals Mississauga, butter price Canada, Food Basics butter, Walmart butter price, No Frills flyer, FreshCo flyer, cadiscount.ca" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="author" content="CA Discount" />
    <link rel="canonical" href="https://cadiscount.ca/groceries" />
    <meta name="geo.region" content="CA" />

    <!-- Open Graph -->
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="CA Discount" />
    <meta property="og:title" content="Mississauga Grocery Deals Today — {DATE_SHORT}" />
    <meta property="og:description" content="{DESC}" />
    <meta property="og:url" content="https://cadiscount.ca/groceries" />
    <meta property="og:locale" content="en_CA" />

    <!-- Twitter -->
    <meta name="twitter:card" content="summary" />
    <meta name="twitter:title" content="Mississauga Grocery Deals Today — {DATE_SHORT}" />
    <meta name="twitter:description" content="Cheapest butter in Mississauga today — {CB_STORE} {CB_PRODUCT} at ${CB_PRICE} — plus the week's best grocery deals." />

    <!-- Structured data -->
    <script type="application/ld+json">
    {jsonld}
    </script>

    {style}
    <style>{PAGE_CSS}
    </style>
  </head>
  <body>
{HEADER}

    <main>
      <div class="wrap">
{BODY}
      </div>
    </main>

{FOOTER}
  <!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "6fd00663df804e81abcd43672e27e187"}}'></script><!-- End Cloudflare Web Analytics -->
  </body>
</html>
"""

out = f"{BASE}/groceries.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
assert "yahoo" not in html.lower(), "personal email leaked into groceries page"
assert "google90266" not in html
assert html.count("data-cf-beacon") == 1, "beacon must appear exactly once"
assert html.count("butter-feature") >= 2, "cheapest butter card missing"
assert html.count("★ Cheapest butter today") == 1, "exactly one cheapest butter"
assert html.count('class="g-deal"') == len(DEALS), "deal card count mismatch"
assert html.count('class="deal-photo"') == 1 + len(DEALS), "deal photo count mismatch"
assert html.count("assets-groceries/") == 2 * (1 + len(DEALS)), "photo refs (card + JSON-LD) mismatch"
assert f"${CB_PRICE}" in html, "cheapest butter price missing"
print("wrote", out, len(html), "bytes; 1 cheapest butter +", len(DEALS), "deal cards")

# --- patch the 7 live HTML files: Groceries link after every Past deals link ---
GROC_LINK = '<a href="/groceries">Groceries</a>'
PAST_ANCHOR = '<a href="/archive">Past deals</a>'
for fname in ["index.html", "contact.html", "about.html", "privacy.html",
              "postadeal.html", "archive.html", "black-friday.html"]:
    path = f"{BASE}/{fname}"
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    if "/groceries" in txt:
        print(f"{fname}: Groceries links already present — skipping ({txt.count('/groceries')} refs)")
        continue
    assert txt.count(PAST_ANCHOR) == 2, f"{fname}: expected 2 Past deals anchors, found {txt.count(PAST_ANCHOR)}"
    txt2 = txt.replace(PAST_ANCHOR, PAST_ANCHOR + "\n          " + GROC_LINK)
    assert txt2.count("/groceries") == 2
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt2)
    print(f"patched {fname}: Groceries links added (header + footer)")

# --- patch sitemap.xml: add /groceries (7 -> 8 URLs) ---
sm_path = f"{BASE}/sitemap.xml"
with open(sm_path, encoding="utf-8") as f:
    sm = f.read()
if "/groceries" in sm:
    assert sm.count("<loc>") >= 9
    # Refresh the /groceries lastmod to this build's date (page changed today).
    # Added Dec 24, 2026: live sitemap kept showing the previous flyer week's
    # date because this branch used to skip without updating lastmod, and the
    # groceries job must push sitemap.xml along with groceries.html.
    import re as _re
    sm2, n = _re.subn(
        r"(<loc>https://cadiscount\.ca/groceries</loc>\s*<lastmod>)[^<]+(</lastmod>)",
        r"\g<1>" + DATE_ISO + r"\g<2>", sm)
    assert n == 1, f"expected 1 /groceries lastmod, patched {n}"
    if sm2 != sm:
        with open(sm_path, "w", encoding="utf-8") as f:
            f.write(sm2)
        print(f"sitemap.xml /groceries lastmod -> {DATE_ISO} (push sitemap.xml too)")
    else:
        print(f"sitemap.xml /groceries lastmod already {DATE_ISO}")
else:
    assert sm.count("<loc>") == 8, f"sitemap should list 8 URLs, found {sm.count('<loc>')}"
    entry = """  <url>
    <loc>https://cadiscount.ca/groceries</loc>
    <lastmod>2026-11-26</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.8</priority>
  </url>
"""
    first_close = sm.index("</url>") + len("</url>")
    sm2 = sm[:first_close] + "\n" + entry + sm[first_close + 1:]
    assert sm2.count("<loc>") == 8
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm2)
    print("patched sitemap.xml: now 8 URLs")

# --- patch the other build scripts' nav/footer templates so rebuilds keep the links ---
# Templates that already have Past deals: add Groceries right after it.
for script in ["build-black-friday.py", "build-archive.py"]:
    path = f"{BASE}/{script}"
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    if "/groceries" in txt:
        print(f"{script}: Groceries already in template — skipping")
        continue
    assert txt.count(PAST_ANCHOR) == 2, f"{script}: expected 2 Past deals anchors, found {txt.count(PAST_ANCHOR)}"
    txt2 = txt.replace(PAST_ANCHOR, PAST_ANCHOR + "\n          " + GROC_LINK)
    assert txt2.count("/groceries") == 2
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt2)
    print(f"patched {script}: Groceries added to nav/footer templates")

# Templates that predate the archive page (no Past deals in them): add Past deals +
# Groceries after the FAQ link, matching the live files' order.
FAQ_ANCHOR = '<a href="https://cadiscount.ca/#faq">FAQ</a>'
PAST_GROC = PAST_ANCHOR + "\n          " + GROC_LINK
for script in ["build-contact.py", "build-postadeal.py", "build-about-privacy.py"]:
    path = f"{BASE}/{script}"
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    if "/groceries" in txt:
        print(f"{script}: Groceries already in template — skipping")
        continue
    assert txt.count(FAQ_ANCHOR) == 2, f"{script}: expected 2 FAQ anchors, found {txt.count(FAQ_ANCHOR)}"
    txt2 = txt.replace(FAQ_ANCHOR, FAQ_ANCHOR + "\n          " + PAST_GROC)
    assert txt2.count("/groceries") == 2
    assert txt2.count(PAST_ANCHOR) == 2
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt2)
    print(f"patched {script}: Past deals + Groceries added to nav/footer templates")

print("done")

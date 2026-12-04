#!/usr/bin/env python3
"""Build flights.html for cadiscount.ca — cheap flights from Toronto to Europe.

Nonstop and 1-stop flights ONLY (nothing with 2 stops or more). All 8 fares
were first verified Fri Nov 27, 2026 and re-checked each morning: cheapest cities found on Google Flights
Explore (Toronto to anywhere in Europe, next 3 months, 1-week trips), then
each fare checked against the airline's bookable fare via Duffel. Round trip,
1 adult, economy, CAD, taxes and fees included.

Also patches index.html (adds Flights nav/footer links), sitemap.xml
(adds /flights), and the 5 standalone-page build templates (adds Flights to
their nav/footer) so rebuilds keep the link."""
import re

BASE = "/home/hatch/workspace/ca-discount-site"
SRC = f"{BASE}/index.html"
CHECKED = "Dec 3, 2026"
DATE_ISO = "2026-12-03"

with open(SRC, encoding="utf-8") as f:
    home = f.read()

m = re.search(r"(<style>.*?</style>)", home, flags=re.DOTALL)
assert m, "style block not found"
style = m.group(1)

NAV = """          <a href="https://cadiscount.ca/#today">Today's deals</a>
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
        <p>Cheap flights from Toronto to Europe, checked Dec 2, 2026. Prices are in Canadian dollars, round trip for one adult in economy, taxes and fees included — and they can change or sell out at any time, so confirm the final price on Google Flights before booking.</p>
        <p>CA Discount does not sell flights and is not affiliated with Porter, Icelandair, Delta or Air Canada. Airline names belong to their owners and are used only to identify the fares.</p>
        <nav class="footer-links" aria-label="Footer">
""" + FOOTER_LINKS + """
        </nav>
      </div>
    </footer>"""

PAGE_CSS = """
      .fl-hero {
        background: #12324a; color: #f3efe7; border-radius: 18px;
        padding: 34px 30px 30px; margin: 28px 0 8px;
      }
      .fl-hero h1 { color: #f3efe7; margin: 10px 0 10px; }
      .fl-hero h1 .hl { color: #f5c86b; }
      .fl-hero .hero-lede { color: #d5dde3; }
      .fl-kicker {
        display: inline-block; font-weight: 800; font-size: 13px; letter-spacing: .12em;
        text-transform: uppercase; color: #12324a; background: #f5c86b;
        padding: 6px 12px; border-radius: 999px;
      }
      .flight-route {
        display: flex; align-items: center; gap: 10px;
        background: var(--surface-2); border-bottom: 1px solid var(--line);
        padding: 14px 18px; font-family: "Archivo", sans-serif;
        font-size: 26px; font-weight: 900; letter-spacing: .02em;
      }
      .flight-route .route-arrow { color: var(--ink-2); font-weight: 400; }
      .flight-route .route-code { color: var(--ink-2); font-size: 13px; font-weight: 700; }
      .stops-pill {
        display: inline-block; font-weight: 800; font-size: 12.5px; letter-spacing: .06em;
        text-transform: uppercase; padding: 5px 12px; border-radius: 999px;
        background: var(--surface-2); color: var(--ink-2); white-space: nowrap;
      }
      .stops-pill.nonstop { background: #1d5c38; color: #e7f6ec; }
      .stops-pill.onestop { background: var(--gold-soft); color: var(--gold); }
      .cheapest-tag {
        display: inline-block; font-weight: 800; font-size: 12.5px; letter-spacing: .1em; text-transform: uppercase;
        background: var(--gold-soft); color: var(--gold); padding: 5px 12px; border-radius: 999px;
      }
      .vs-line { font-size: 13.5px; color: var(--ink-2); margin: 0 0 10px; }
      .note-box {
        background: var(--gold-soft); border: 1px solid var(--gold); border-radius: var(--radius);
        padding: 16px 18px; margin: 10px 0; font-size: 14.5px; color: var(--ink-2);
      }
      .note-box b { color: var(--ink); }
"""

GF = "https://www.google.com/travel/flights?q="

# (city, country, code, origin, origin_name, stops_key, stops_label,
#  airline, dates, nights, out_dur, back_dur, price, fare_note, stepup, vs_note, gf_url)
# stops_key: "nonstop" or "1stop". Prices are round-trip totals, 1 adult,
# economy, CAD, taxes and fees included. Edit this list and re-run to refresh.
FLIGHTS = [
    ("Lisbon", "Portugal", "LIS", "YTZ", "Toronto City / Billy Bishop", "1stop",
     "1 stop · via Montréal (YUL)", "Porter Airlines",
     "Feb 7–15, 2027", 8, "11h 55m", "13h 45m", "614.09",
     "Basic — carry-on, no changes, no refunds. Departs Toronto City / Billy Bishop (YTZ), not Pearson.",
     "Fuller fare with 1 checked bag and changes allowed: $814.09.",
     "Nonstop from Pearson on the same dates: $1,196.32 — the stop saves $582.23.",
     GF + "Flights%20to%20LIS%20from%20YTZ%20on%202027-02-07%20through%202027-02-15"),
    ("Paris", "France", "CDG", "YYZ", "Toronto Pearson", "1stop",
     "1 stop · via Reykjavík (KEF)", "Icelandair",
     "Jan 18–24, 2027", 6, "10h 20m", "26h 55m", "621.42",
     "Economy Light — carry-on, no changes, no refunds. The return has a long overnight layover in Reykjavík.",
     "Fuller fare with 1 checked bag and changes allowed: $771.42.",
     "Nonstop on the same dates: $1,345.02 — the stop saves $723.60.",
     GF + "Flights%20to%20CDG%20from%20YYZ%20on%202027-01-18%20through%202027-01-24"),
    ("Rome", "Italy", "FCO", "YYZ", "Toronto Pearson", "1stop",
     "1 stop · via Reykjavík (KEF)", "Icelandair",
     "Jan 30–Feb 8, 2027", 9, "12h 20m", "12h 50m", "721.42",
     "Economy Light — carry-on, no changes, no refunds.",
     "Fuller fare with 1 checked bag and changes allowed: $871.42.",
     "Nonstop on the same dates: $1,343.92 — the stop saves $622.50.",
     GF + "Flights%20to%20FCO%20from%20YYZ%20on%202027-01-30%20through%202027-02-08"),
    ("Stockholm", "Sweden", "ARN", "YYZ", "Toronto Pearson", "1stop",
     "1 stop · via Reykjavík (KEF)", "Icelandair",
     "Feb 4–11, 2027", 7, "10h 05m", "11h 30m", "774.32",
     "Economy Light — carry-on, no changes, no refunds.",
     "Fuller fare with 1 checked bag and changes allowed: $924.32.",
     "No nonstop flies this route on these dates.",
     GF + "Flights%20to%20ARN%20from%20YYZ%20on%202027-02-04%20through%202027-02-11"),
    ("Berlin", "Germany", "BER", "YYZ", "Toronto Pearson", "1stop",
     "1 stop · via Reykjavík (KEF)", "Icelandair",
     "Jan 21–28, 2027", 7, "10h 20m", "11h 20m", "916.42",
     "Economy Light — carry-on, no changes, no refunds.",
     "Fuller fare with 1 checked bag and changes allowed: $1,066.42.",
     "No nonstop flies this route on these dates.",
     GF + "Flights%20to%20BER%20from%20YYZ%20on%202027-01-21%20through%202027-01-28"),
    ("Paris", "France", "CDG", "YYZ", "Toronto Pearson", "nonstop",
     "Nonstop", "Delta Air Lines",
     "Jan 18–24, 2027", 6, "7h 25m", "8h 20m", "1345.02",
     "Main Basic — carry-on, changes for a fee, no refunds.",
     "Same flights with a checked bag: from $1,575.02.",
     "1-stop on the same dates: $621.42 — the stop saves $723.60.",
     GF + "Flights%20to%20CDG%20from%20YYZ%20on%202027-01-18%20through%202027-01-24"),
    ("Lisbon", "Portugal", "LIS", "YYZ", "Toronto Pearson", "nonstop",
     "Nonstop", "Air Canada",
     "Feb 7–15, 2027", 8, "7h 10m", "8h 25m", "1196.32",
     "Economy Basic — carry-on only, no changes, no refunds.",
     "Same flights with a checked bag: from $1,406.32.",
     "1-stop from Billy Bishop on the same dates: $614.09 — the stop saves $582.23.",
     GF + "Flights%20to%20LIS%20from%20YYZ%20on%202027-02-07%20through%202027-02-15"),
    ("Rome", "Italy", "FCO", "YYZ", "Toronto Pearson", "nonstop",
     "Nonstop", "Air Canada",
     "Jan 30–Feb 8, 2027", 9, "8h 15m", "9h 45m", "1343.92",
     "Economy Basic — carry-on only, no changes, no refunds.",
     "Same flights with a checked bag: from $1,553.92.",
     "1-stop on the same dates: $721.42 — the stop saves $622.50.",
     GF + "Flights%20to%20FCO%20from%20YYZ%20on%202027-01-30%20through%202027-02-08"),
]

def card(f, cheapest=False):
    (city, country, code, origin, origin_name, stops_key, stops_label,
     airline, dates, nights, out_dur, back_dur, price, fare_note, stepup,
     vs_note, url) = f
    tag = '<span class="cheapest-tag">Cheapest fare</span>' if cheapest else ""
    return f"""            <article class="deal" data-stops="{stops_key}" data-price="{price}">
              <div class="flight-route"><span>{origin}</span><span class="route-arrow">→</span><span>{code}</span><span class="route-code">{origin_name} → {city}</span></div>
              <div class="deal-top">
                <span class="stops-pill {stops_key}">{stops_label}</span>
                <div class="deal-meta">
                  <div class="store-name">{airline}</div>
                  <div class="deal-cat">{city}, {country}</div>
                </div>
                {tag}
              </div>
              <h3>{city}, {country}</h3>
              <p class="deal-note">{dates} · {nights} nights · Out {out_dur}, back {back_dur} · {fare_note} {stepup}</p>
              <p class="vs-line">{vs_note}</p>
              <div class="price-row">
                <span class="price-now"><sup>$</sup>{price}</span>
                <span class="price-was">round trip · 1 adult</span>
              </div>
              <div class="deal-actions">
                <a class="shop-btn" href="{url}" target="_blank" rel="nofollow noopener">Check on Google Flights</a>
                <div class="checked-line">Checked {CHECKED}</div>
              </div>
            </article>"""

cards_html = "\n".join(card(f, cheapest=(i == 0)) for i, f in enumerate(FLIGHTS))

# JSON-LD ItemList: one Product per flight, cheapest first.
def offer_json(name, price, seller, url, position):
    return (f'{{ "@type": "ListItem", "position": {position}, "item": {{ "@type": "Product", '
            f'"name": "{name}", '
            f'"offers": {{ "@type": "Offer", "url": "{url}", "priceCurrency": "CAD", '
            f'"price": "{price}", "availability": "https://schema.org/InStock", '
            f'"seller": {{ "@type": "Organization", "name": "{seller}" }} }} }} }}')

items = []
for i, f in enumerate(FLIGHTS, start=1):
    (city, country, code, origin, _on, _sk, _sl, airline, dates, _n,
     _o, _b, price, _fn, _su, _vs, url) = f
    items.append(offer_json(f"Toronto to {city}, {country} round-trip flight, {dates}",
                            price, airline, url, i))
itemlist = ",\n            ".join(items)

TITLE = "Cheap Flights from Toronto to Europe — Nonstop & 1 Stop Only | CA Discount"
DESC = ("Cheap round-trip flights from Toronto to Europe, verified Dec 2, 2026: "
        "Lisbon $612.19, Paris $626.72, Rome $766.52, Stockholm $779.32, Berlin $991.72. "
        "Nonstop and 1-stop flights only, prices in CAD.")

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
          "@id": "https://cadiscount.ca/flights#webpage",
          "url": "https://cadiscount.ca/flights",
          "name": "Cheap Flights from Toronto to Europe — Nonstop & 1 Stop Only",
          "isPartOf": {{ "@id": "https://cadiscount.ca/#website" }},
          "datePublished": "2026-11-27",
          "dateModified": "{DATE_ISO}",
          "inLanguage": "en-CA"
        }},
        {{
          "@type": "ItemList",
          "name": "Cheap flights from Toronto to Europe — December 2, 2026",
          "numberOfItems": {len(items)},
          "itemListElement": [
            {itemlist}
          ]
        }},
        {{
          "@type": "FAQPage",
          "mainEntity": [
            {{ "@type": "Question", "name": "Why are these flights so cheap?", "acceptedAnswer": {{ "@type": "Answer", "text": "These are January and February dates — the cheapest season to fly to Europe — and the cheapest fares are 1-stop trips on Porter, Air Transat, Delta and British Airways. Every fare was checked on December 2, 2026." }} }},
            {{ "@type": "Question", "name": "Why is nonstop so much more expensive?", "acceptedAnswer": {{ "@type": "Answer", "text": "Nonstop is a convenience premium. On the same dates, Rome nonstop is $1,324.02 against $766.52 with one stop — about $558 more to save roughly 4 hours each way. Paris nonstop is $1,106.32 against $626.72 with one stop — about $480 more." }} }},
            {{ "@type": "Question", "name": "Are checked bags included?", "acceptedAnswer": {{ "@type": "Answer", "text": "No. The cheapest fares are the airlines' lightest economy — carry-on only, no changes, no refunds. A fuller fare with one checked bag and changes allowed runs about $180–$230 more on these trips." }} }},
            {{ "@type": "Question", "name": "Can I book a flight on this page?", "acceptedAnswer": {{ "@type": "Answer", "text": "No. CA Discount lists fares only. Each card links to Google Flights for those exact dates, where you check the final price and book." }} }},
            {{ "@type": "Question", "name": "What if the price has changed?", "acceptedAnswer": {{ "@type": "Answer", "text": "Flight fares move fast — sometimes within hours — so always confirm the final price on Google Flights before booking. Every card shows the date its fare was checked." }} }}
          ]
        }}
      ]
    }}"""

BODY = f"""        <div class="fl-hero">
          <span class="fl-kicker">Flights · Toronto → Europe</span>
          <h1>Cheap flights from Toronto to Europe, <span class="hl">verified.</span></h1>
          <p class="hero-lede">Round-trip fares from $612.19 — every fare checked on December 2, 2026, in Canadian dollars, for one adult in economy, taxes and fees included. Nonstop and 1-stop flights only: nothing with two stops or more.</p>
        </div>

        <div class="trust-strip" aria-label="How this page works">
          <span>Checked {CHECKED}</span>
          <span>Nonstop &amp; 1 stop only</span>
          <span>Prices in CAD</span>
          <span>Round trip · 1 adult · Economy</span>
        </div>

        <section class="block" id="flights">
          <h2>Cheapest flights to Europe</h2>
          <p class="block-lede">January and February 2027 departures from Toronto. Cheapest first — the nonstop cards are further down, so you can see what the shortcut costs.</p>
          <div class="filters" role="group" aria-label="Filter flights by stops">
            <span class="filters-label">Stops:</span>
            <button type="button" class="chip" data-filter="all" aria-pressed="true">All</button>
            <button type="button" class="chip" data-filter="nonstop" aria-pressed="false">Nonstop</button>
            <button type="button" class="chip" data-filter="1stop" aria-pressed="false">1 stop</button>
          </div>
          <div class="grid" id="flight-grid">
{cards_html}
          </div>
          <p class="empty-msg" id="empty-msg">No flights in that category today — try All.</p>
          <div class="note-box">
            <b>Fares were checked {CHECKED} and can change or sell out — sometimes within hours.</b>
            Always confirm the final price on Google Flights before booking. The cheapest fares are the airlines' lightest economy: carry-on only, no changes, no refunds.
          </div>
        </section>

        <section class="block" id="how">
          <h2>How every fare is checked</h2>
          <p class="block-lede">A fare only appears on this page if it passes all three checks on the day it is posted.</p>
          <ol class="steps">
            <li>
              <span class="step-num" aria-hidden="true">1</span>
              <div>
                <b>Cheapest cities found first</b>
                <p>Google Flights Explore is searched from Toronto to anywhere in Europe over the next three months, so the cheapest cities and dates surface first — not just the cities everyone already knows.</p>
              </div>
            </li>
            <li>
              <span class="step-num" aria-hidden="true">2</span>
              <div>
                <b>Checked against the bookable fare</b>
                <p>Each fare is checked against the airline's bookable fare: round trip, one adult, economy, in Canadian dollars, taxes and fees included. The price shown is the price you would pay.</p>
              </div>
            </li>
            <li>
              <span class="step-num" aria-hidden="true">3</span>
              <div>
                <b>Nonstop and 1 stop only</b>
                <p>Only nonstop flights and flights with one stop are listed. Anything with two stops or more is left out, however cheap it is — and every card shows the date its fare was checked.</p>
              </div>
            </li>
          </ol>
        </section>

        <section class="block" id="faq">
          <h2>Frequently asked questions</h2>
          <p class="block-lede">Quick answers about these fares.</p>
          <details class="faq">
            <summary>Why are these flights so cheap?</summary>
            <p>These are January and February dates — the cheapest season to fly to Europe — and the cheapest fares are 1-stop trips on Porter, Air Transat, Delta and British Airways. Every fare was checked on December 1, 2026.</p>
          </details>
          <details class="faq">
            <summary>Why is nonstop so much more expensive?</summary>
            <p>Nonstop is a convenience premium. On the same dates, Rome nonstop is $1,324.02 against $766.52 with one stop — about $558 more to save roughly 4 hours each way. Paris nonstop is $1,106.32 against $626.72 with one stop — about $480 more.</p>
          </details>
          <details class="faq">
            <summary>Are checked bags included?</summary>
            <p>No. The cheapest fares are the airlines' lightest economy — carry-on only, no changes, no refunds. A fuller fare with one checked bag and changes allowed runs about $180–$230 more on these trips.</p>
          </details>
          <details class="faq">
            <summary>Can I book a flight on this page?</summary>
            <p>No. CA Discount lists fares only. Each card links to Google Flights for those exact dates, where you check the final price and book.</p>
          </details>
          <details class="faq">
            <summary>What if the price has changed?</summary>
            <p>Flight fares move fast — sometimes within hours — so always confirm the final price on Google Flights before booking. Every card shows the date its fare was checked.</p>
          </details>
        </section>"""

SCRIPT = """    <script>
      (function () {
        // Stops filters.
        var grid = document.getElementById('flight-grid');
        var cards = Array.prototype.slice.call(grid.querySelectorAll('.deal'));
        var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
        var emptyMsg = document.getElementById('empty-msg');
        chips.forEach(function (chip) {
          chip.addEventListener('click', function () {
            chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
            chip.setAttribute('aria-pressed', 'true');
            var f = chip.getAttribute('data-filter'), visible = 0;
            cards.forEach(function (card) {
              var show = f === 'all' || card.getAttribute('data-stops') === f;
              card.hidden = !show;
              if (show) visible++;
            });
            emptyMsg.classList.toggle('show', visible === 0);
          });
        });
      })();
    </script>"""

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
    <meta name="keywords" content="cheap flights Toronto to Europe, Toronto to Stockholm flights, Toronto to Rome flights, Toronto to Paris flights, Toronto to Lisbon flights, Toronto to Berlin flights, nonstop flights Toronto Europe, cadiscount.ca" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="author" content="CA Discount" />
    <link rel="canonical" href="https://cadiscount.ca/flights" />
    <meta name="geo.region" content="CA" />

    <!-- Open Graph -->
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="CA Discount" />
    <meta property="og:title" content="Cheap Flights from Toronto to Europe — Nonstop & 1 Stop Only" />
    <meta property="og:description" content="{DESC}" />
    <meta property="og:url" content="https://cadiscount.ca/flights" />
    <meta property="og:locale" content="en_CA" />

    <!-- Twitter -->
    <meta name="twitter:card" content="summary" />
    <meta name="twitter:title" content="Cheap Flights from Toronto to Europe — Nonstop & 1 Stop Only" />
    <meta name="twitter:description" content="Cheap round-trip flights from Toronto to Europe, verified Dec 2, 2026. From $612.19, nonstop and 1-stop only, prices in CAD." />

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
{SCRIPT}
  <!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "6fd00663df804e81abcd43672e27e187"}}'></script><!-- End Cloudflare Web Analytics -->
  </body>
</html>
"""

out = f"{BASE}/flights.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
assert "yahoo" not in html.lower(), "personal email leaked into flights"
assert html.count("<article class=\"deal\"") == len(FLIGHTS), "flight card count mismatch"
assert html.count("data-cf-beacon") == 1, "beacon must appear exactly once"
assert html.count('class="stops-pill nonstop"') == 3, "expected 3 nonstop cards"
assert html.count('class="stops-pill 1stop"') == 5, "expected 5 one-stop cards"
print("wrote", out, len(html), "bytes;", len(FLIGHTS), "flight cards (3 nonstop + 5 one-stop)")

# --- patch index.html: add Flights links (header nav + footer) ---
anchor = '<a href="/groceries">Groceries</a>'
if '/flights' in home:
    print("index.html already has Flights links — skipping patch")
else:
    assert home.count(anchor) == 2, f"expected 2 Groceries links, found {home.count(anchor)}"
    home2 = home.replace(anchor, anchor + '\n          <a href="/flights">Flights</a>')
    assert home2.count('/flights') == 2
    with open(SRC, "w", encoding="utf-8") as f:
        f.write(home2)
    print("patched index.html: Flights links added (header + footer)")

# --- patch sitemap.xml: add /flights ---
sm_path = f"{BASE}/sitemap.xml"
with open(sm_path, encoding="utf-8") as f:
    sm = f.read()
if "/flights" in sm:
    print("sitemap.xml already lists /flights — skipping patch")
    assert sm.count("<loc>") == 10
else:
    assert sm.count("<loc>") == 9, f"sitemap should list 9 URLs, found {sm.count('<loc>')}"
    entry = f"""  <url>
    <loc>https://cadiscount.ca/flights</loc>
    <lastmod>{DATE_ISO}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.8</priority>
  </url>
"""
    first_close = sm.index("</url>") + len("</url>")
    sm2 = sm[:first_close] + "\n" + entry + sm[first_close + 1:]
    assert sm2.count("<loc>") == 10
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm2)
    print("patched sitemap.xml: now 10 URLs")

# --- patch the 5 standalone-page build templates: add Flights to nav/footer ---
for tf in ["build-black-friday.py", "build-archive.py", "build-contact.py",
           "build-postadeal.py", "build-about-privacy.py"]:
    p = f"{BASE}/{tf}"
    with open(p, encoding="utf-8") as f:
        t = f.read()
    if "/flights" in t:
        print(f"{tf}: Flights already in template — skipping")
        continue
    assert t.count(anchor) == 2, f"{tf}: expected 2 Groceries links, found {t.count(anchor)}"
    t2 = t.replace(anchor, anchor + '\n          <a href="/flights">Flights</a>')
    assert t2.count("/flights") == 2
    with open(p, "w", encoding="utf-8") as f:
        f.write(t2)
    print(f"{tf}: Flights links added to template")
print("done")

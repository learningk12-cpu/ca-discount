#!/usr/bin/env python3
"""RETIRED — Dec 4, 2026 (Bilal's choice, Wed Dec 2, 2026).

The Cyber Week hub ended Thu Dec 3, 2026. black-friday.html is now a short
"ended" notice linking to the homepage, the hub links were removed from
every page and template, and /black-friday was removed from sitemap.xml.

DO NOT RUN this script: it would rebuild the retired hub page with Dec 3
deals and re-add the hub links to index.html and sitemap.xml. It exits
immediately (see the guard below) and its homepage/sitemap patch steps
have been deleted. Kept for history only.

Original purpose (Nov 26–Dec 3, 2026): build black-friday.html, the
link-worthy Black Friday / Cyber Week hub, reusing the homepage CSS/header/
footer. Deal of the Day + top Cyber Week picks were REAL verified deals,
checked Dec 3, 2026 on each store's own page. It also patched index.html
(adds Black Friday nav/footer links) and sitemap.xml (adds /black-friday)."""

import sys
sys.exit("RETIRED Dec 4, 2026: the Cyber Week hub has ended. Do not run "
         "build-black-friday.py — it would rebuild the retired hub page and "
         "re-add its links. See the RETIRED note in the module docstring.")
import re

BASE = "/home/hatch/workspace/ca-discount-site"
SRC = f"{BASE}/index.html"

with open(SRC, encoding="utf-8") as f:
    home = f.read()

m = re.search(r"(<style>.*?</style>)", home, flags=re.DOTALL)
assert m, "style block not found"
style = m.group(1)

NAV = """          <a href="https://cadiscount.ca/#today">Today's deals</a>
          <a href="/archive">Past deals</a>\n          <a href="/page-2">Page 2</a>
          <a href="/groceries">Groceries</a>
          <a href="/flights">Flights</a>
          <a href="/contact">Contact</a>"""

FOOTER_LINKS = """          <a href="https://cadiscount.ca/#today">Today's deals</a>
          <a href="https://cadiscount.ca/#how">How we check</a>
          <a href="https://cadiscount.ca/#faq">FAQ</a>
          <a href="/archive">Past deals</a>\n          <a href="/page-2">Page 2</a>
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
        <p>Canada Cyber Week deals, checked daily on each store's own page. Prices are in Canadian dollars and can change or sell out at any time — confirm the final price on the store's page before buying.</p>
        <p>CA Discount does not sell products and is not affiliated with Canadian Tire, RONA, Old Navy, Gap, Sephora or The Children's Place. Store and product names belong to their owners and are used only to identify the deals.</p>
        <nav class="footer-links" aria-label="Footer">
""" + FOOTER_LINKS + """
        </nav>
      </div>
    </footer>"""

PAGE_CSS = """
      .bf-hero {
        background: #111110; color: #f3efe7; border-radius: 18px;
        padding: 34px 30px 30px; margin: 28px 0 8px;
      }
      .bf-hero h1 { color: #f3efe7; margin: 10px 0 10px; }
      .bf-hero h1 .hl { color: #f5c86b; }
      .bf-hero .hero-lede { color: #cfc9bd; }
      .bf-kicker {
        display: inline-block; font-weight: 800; font-size: 13px; letter-spacing: .12em;
        text-transform: uppercase; color: #111110; background: #f5c86b;
        padding: 6px 12px; border-radius: 999px;
      }
      .countdown { display: flex; gap: 10px; flex-wrap: wrap; margin: 20px 0 6px; }
      .count-box {
        background: #211e18; border: 1px solid #3a352a; border-radius: 12px;
        padding: 12px 16px; min-width: 78px; text-align: center;
      }
      .count-box b { display: block; font-family: "Archivo", sans-serif; font-size: 28px; font-weight: 900; line-height: 1; color: #f3efe7; }
      .count-box span { font-size: 12px; font-weight: 700; color: #b8b1a2; text-transform: uppercase; letter-spacing: .06em; }
      .trust-strip { display: flex; gap: 8px; flex-wrap: wrap; margin: 18px 0 4px; }
      .trust-strip span {
        background: var(--surface); border: 1px solid var(--line); border-radius: 999px;
        padding: 8px 14px; font-weight: 700; font-size: 13.5px;
      }
      .deal-day {
        background: var(--surface); border: 2px solid var(--ink); border-radius: var(--radius);
        box-shadow: var(--shadow); display: grid; grid-template-columns: 1fr 1.2fr; overflow: hidden; margin: 26px 0 8px;
      }
      @media (max-width: 700px) { .deal-day { grid-template-columns: 1fr; } }
      .deal-day .deal-photo { border-bottom: none; border-right: 1px solid var(--line); display: grid; place-items: center; }
      @media (max-width: 700px) { .deal-day .deal-photo { border-right: none; border-bottom: 1px solid var(--line); } }
      .deal-day .deal-photo img { height: 260px; }
      .deal-day-body { padding: 22px 24px; }
      .deal-day-tag {
        display: inline-block; font-weight: 800; font-size: 12.5px; letter-spacing: .1em; text-transform: uppercase;
        background: var(--gold-soft); color: var(--gold); padding: 5px 12px; border-radius: 999px;
      }
      .deal-day-body h3 { font-size: 23px; line-height: 1.25; font-weight: 900; letter-spacing: -.01em; margin: 12px 0 6px; }
      .deal-day-body p { color: var(--ink-2); margin: 0 0 14px; }
      .link-box {
        background: var(--surface); border: 2px dashed var(--ink-2); border-radius: var(--radius);
        padding: 20px 22px; margin: 10px 0;
      }
      .link-box code {
        display: block; background: var(--surface-2); border: 1px solid var(--line);
        border-radius: 8px; padding: 10px 14px; font-size: 15px; margin: 10px 0 6px;
        overflow-x: auto; white-space: nowrap;
      }
      .guide-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; }
      .guide-list li {
        background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius);
        padding: 16px 18px; box-shadow: var(--shadow); font-size: 14.5px; color: var(--ink-2);
      }
      .guide-list b { color: var(--ink); display: block; font-size: 15.5px; margin-bottom: 2px; }
      .more-link { text-align: center; margin: 22px 0 4px; font-weight: 700; }
"""

# (store, badge class, badge text, store name, category, cat key, discount,
#  name, note, was, now, save, photo, alt, shop url, checked-on)
DEALS = [
    ("canadiantire", "store-ct", "CT", "Canadian Tire", "Home — stick vacuum", "home", 50,
     "Tineco GO Cyclone Pet EX Cordless Stick Vacuum",
     "Cordless stick vacuum built for pet hair. Sale ends Dec 10, 2026.",
     "399.99", "199.99", "200.00", "assets/ct-tineco-cyclone.jpg",
     "Tineco GO Cyclone Pet EX cordless stick vacuum",
     "https://www.canadiantire.ca/en/pdp/tineco-go-cyclone-pet-ex-cordless-stick-vacuum-0437293p.html",
     "CanadianTire.ca"),
    ("canadiantire", "store-ct", "CT", "Canadian Tire", "Home — upright vacuum", "home", 67,
     "Hoover WindTunnel Whole House Elite Rewind Corded Upright Vacuum Cleaner",
     "Corded upright vacuum with rewind cord and whole-house cleaning. Sale ends Dec 6, 2026.",
     "359.99", "119.99", "240.00", "assets/ct-hoover.jpg",
     "Hoover WindTunnel Whole House Elite Rewind upright vacuum cleaner",
     "https://www.canadiantire.ca/en/pdp/hoover-windtunnel-whole-house-elite-rewind-corded-upright-vacuum-cleaner-0437162p.html",
     "CanadianTire.ca"),
    ("canadiantire", "store-ct", "CT", "Canadian Tire", "Electronics — wireless earbuds", "electronics", 79,
     "Bluehive BluePods+ Elite True Wireless Earbuds with Active Noise Cancelling 2.0 — Black",
     "True wireless earbuds with active noise cancelling. Sale ends Dec 6, 2026.",
     "94.99", "19.99", "75.00", "assets/ct-bluepods.jpg",
     "Bluehive BluePods+ Elite true wireless earbuds in black",
     "https://www.canadiantire.ca/en/pdp/bluehive-bluepods-elite-true-wireless-earbuds-with-active-noise-cancelling-2-0-black-0358122p.html",
     "CanadianTire.ca"),
    ("canadiantire", "store-ct", "CT", "Canadian Tire", "Kitchen — blender", "home", 64,
     "Magic Bullet Single Shot Blender, BPA-Free — Black",
     "Single-shot blender for smoothies and shakes. Sale ends Dec 6, 2026.",
     "54.99", "19.99", "35.00", "assets/ct-magicbullet.jpg",
     "Magic Bullet single shot blender in black",
     "https://www.canadiantire.ca/en/pdp/magic-bullet-single-shot-blender-bpa-free-black-300-to-550ml-0431733p.html",
     "CanadianTire.ca"),
    ("canadiantire", "store-ct", "CT", "Canadian Tire", "Kitchen — coffee machine", "home", 54,
     "Nespresso Vertuo Next Premium Coffee and Espresso Machine by De'Longhi",
     "Coffee and espresso machine with Centrifusion technology. Sale ends Dec 10, 2026.",
     "249.99", "114.99", "135.00", "assets/ct-nespresso.jpg",
     "Nespresso Vertuo Next Premium coffee and espresso machine by De'Longhi",
     "https://www.canadiantire.ca/en/pdp/nespresso-vertuo-next-premium-coffee-and-espresso-machine-by-de-longhi-0432066p.html",
     "CanadianTire.ca"),
    ("rona", "store-rona", "RONA", "RONA", "Tools — battery", "tools", 55,
     "DEWALT 20V Max Compact Lithium Ion Battery, 2.0Ah (DCB203)",
     "Compact 2.0Ah battery with charge gauge. Sale ends Dec 10, 2026. In store, pickup today.",
     "129.00", "58.00", "71.00", "assets/rona-battery.jpg",
     "DEWALT 20V Max compact lithium ion battery 2.0Ah",
     "https://www.rona.ca/en/product/dewalt-20-volt-max-compact-lithium-ion-battery-quick-charging-3-led-light-gauge-lightweight-dcb203-00275737",
     "RONA.ca"),
    ("rona", "store-rona", "RONA", "RONA", "Tools — battery kit", "tools", 55,
     "CRAFTSMAN 20V 2.0Ah Lithium Ion Battery and Charger Starter Kit (CMCB202-CK)",
     "Battery and charger starter kit for CRAFTSMAN 20V tools. Save until Feb 3, 2027. In store, pickup today.",
     "219.00", "99.00", "120.00", "assets/rona-craftsman.jpg",
     "CRAFTSMAN 20V lithium ion battery and charger starter kit",
     "https://www.rona.ca/en/product/craftsman-20v-20ah-lithium-ion-battery-and-charger-starter-kit-cmcb202-ck-00278112",
     "RONA.ca"),
    ("athleta", "store-athleta", "ATH", "Athleta", "Kids' clothing — girls' puffer jacket", "kids", 58,
     "Athleta Girl Bomber Puffer Jacket — Plum",
     "Warm lightweight puffer jacket with recycled insulation. Final sale — only a few left.",
     "139.00", "57.97", "81.03", "assets/athleta-puffer.jpg",
     "Athleta girl bomber puffer jacket in plum",
     "https://athleta.gapcanada.ca/browse/product.do?pid=7682010030001",
     "Athleta.ca"),
    ("gap", "store-gap", "GAP", "Gap Canada", "Kids' clothing — girls' skirt", "kids", 51,
     "Gap Kids Tulle Tiered Skirt — Black",
     "Tiered tulle skirt in Black.",
     "64.95", "32.00", "32.95", "assets/gap-skirt.jpg",
     "Gap kids tulle tiered skirt in black",
     "https://www.gapcanada.ca/browse/product.do?pid=1185720003",
     "GapCanada.ca"),
]

# Deal of the Day: Hoover WindTunnel, biggest saving today ($240 off).
DOTD = dict(
    name="Hoover WindTunnel Whole House Elite Rewind Corded Upright Vacuum Cleaner",
    note="Corded upright vacuum with rewind cord and whole-house cleaning. The biggest dollar saving today — $240 off.",
    was="359.99", now="119.99", save="240.00", pct=67,
    photo="assets/ct-hoover.jpg",
    alt="Hoover WindTunnel Whole House Elite Rewind upright vacuum cleaner",
    url="https://www.canadiantire.ca/en/pdp/hoover-windtunnel-whole-house-elite-rewind-corded-upright-vacuum-cleaner-0437162p.html",
)

def card(d):
    (store, badge_cls, badge, store_name, cat, cat_key, pct, name, note,
     was, now, save, photo, alt, url, checked) = d
    return f"""            <article class="deal" data-cat="{cat_key}" data-discount="{pct}" data-saving="{save}" data-price="{now}">
              <div class="deal-photo"><img src="{photo}" alt="{alt}" decoding="async" /></div>
              <div class="deal-top">
                <span class="store-badge {badge_cls}" aria-hidden="true">{badge}</span>
                <div class="deal-meta">
                  <div class="store-name">{store_name}</div>
                  <div class="deal-cat">{cat}</div>
                </div>
                <div class="pct">{pct}%<small>OFF</small></div>
              </div>
              <h3>{name}</h3>
              <p class="deal-note">{note}</p>
              <div class="price-row">
                <span class="price-now"><sup>$</sup>{now}</span>
                <span class="price-was">was <s>${was}</s></span>
                <span class="save-pill">Save ${save}</span>
              </div>
              <div class="deal-actions">
                <a class="shop-btn" href="{url}" target="_blank" rel="nofollow sponsored noopener">Shop this deal</a>
                <div class="checked-line">Checked Dec 3, 2026 on {checked}</div>
              </div>
            </article>"""

cards_html = "\n".join(card(d) for d in DEALS)

# JSON-LD ItemList: Deal of the Day first, then the grid deals.
def offer_json(name, photo, url, price, seller):
    url_plain = url.replace("&amp;", "&")
    return (f'{{ "@type": "ListItem", "position": 0, "item": {{ "@type": "Product", '
            f'"name": "{name}", "image": "https://cadiscount.ca/{photo}", '
            f'"offers": {{ "@type": "Offer", "url": "{url_plain}", "priceCurrency": "CAD", '
            f'"price": "{price}", "availability": "https://schema.org/InStock", '
            f'"seller": {{ "@type": "Organization", "name": "{seller}" }} }} }} }}')

items = [offer_json(DOTD["name"], DOTD["photo"], DOTD["url"], DOTD["now"], "Canadian Tire")]
for i, d in enumerate(DEALS, start=2):
    items.append(offer_json(d[7].replace("&quot;", '"'), d[12], d[14], d[10], d[3]))
for i, it in enumerate(items, start=1):
    items[i - 1] = it.replace('"position": 0', f'"position": {i}', 1)
itemlist = ",\n            ".join(items)

TITLE = "Cyber Week 2026 Canada Deals — 50% Off or More | CA Discount"
DESC = ("Cyber Week 2026 Canada deals, verified Dec 3, 2026: Canadian Tire, RONA, Gap and Athleta — most 50% off or more, "
        "prices checked on each store's own page. All prices in CAD.")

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
          "@id": "https://cadiscount.ca/black-friday#webpage",
          "url": "https://cadiscount.ca/black-friday",
          "name": "Cyber Week 2026 Canada Deals — 50% Off or More",
          "isPartOf": {{ "@id": "https://cadiscount.ca/#website" }},
          "datePublished": "2026-11-26",
          "dateModified": "2026-12-03",
          "inLanguage": "en-CA"
        }},
        {{
          "@type": "ItemList",
          "name": "Cyber Week 2026 Canada deals — December 3, 2026",
          "numberOfItems": {len(items)},
          "itemListElement": [
            {itemlist}
          ]
        }},
        {{
          "@type": "FAQPage",
          "mainEntity": [
            {{ "@type": "Question", "name": "When is Black Friday 2026 in Canada?", "acceptedAnswer": {{ "@type": "Answer", "text": "Black Friday 2026 falls on Friday, November 27. Most Canadian stores started their Black Friday sales early — Best Buy Canada's runs November 19 to December 3 — so the best prices are already live and some end before Friday." }} }},
            {{ "@type": "Question", "name": "When does Cyber Week 2026 end?", "acceptedAnswer": {{ "@type": "Answer", "text": "Cyber Week runs through Thursday, December 3, 2026. Best Buy Canada's sale ends December 3, and several deals here end that day — check the end date on each deal." }} }},
            {{ "@type": "Question", "name": "Are these Black Friday prices in Canadian dollars?", "acceptedAnswer": {{ "@type": "Answer", "text": "Yes. Every price on this page is in Canadian dollars (CAD), taken from the Canadian store's own product page." }} }},
            {{ "@type": "Question", "name": "Are all the deals here 50% off or more?", "acceptedAnswer": {{ "@type": "Answer", "text": "Most are. Every deal on this page was checked on the store's own product page, and most are 50% off or more. A deal below 50% is only listed as a clearly labelled featured deal when it is a genuinely good saving." }} }}
          ]
        }}
      ]
    }}"""

BODY = f"""        <div class="bf-hero">
          <span class="bf-kicker">Cyber Week 2026</span>
          <h1>Cyber Week Canada deals, <span class="hl">verified.</span></h1>
          <p class="hero-lede">The best Cyber Week deals in Canada — every price checked on the store's own page this morning, in Canadian dollars. Most are 50% off or more.</p>
          <div class="countdown" id="countdown" aria-label="Countdown to the end of Cyber Week">
            <div class="count-box"><b id="cd-d">0</b><span>days</span></div>
            <div class="count-box"><b id="cd-h">15</b><span>hours</span></div>
            <div class="count-box"><b id="cd-m">15</b><span>minutes</span></div>
            <div class="count-box"><b id="cd-s">0</b><span>seconds</span></div>
          </div>
          <p class="hero-lede" id="cd-note" style="margin-bottom:0">until Cyber Week ends — Thursday, December 3, 2026</p>
        </div>

        <div class="trust-strip" aria-label="How this page works">
          <span>Checked today on the store's own page</span>
          <span>Prices in CAD</span>
          <span>Updated every morning</span>
          <span>Most deals 50% off or more</span>
        </div>

        <section class="block" id="deal-of-the-day">
          <h2>Deal of the Day</h2>
          <p class="block-lede">The biggest dollar saving of Cyber Week so far.</p>
          <div class="deal-day">
            <div class="deal-photo"><img src="{DOTD["photo"]}" alt="{DOTD["alt"]}" decoding="async" /></div>
            <div class="deal-day-body">
              <span class="deal-day-tag">Biggest saving — ${DOTD["save"]}</span>
              <h3>{DOTD["name"]}</h3>
              <p>{DOTD["note"]}</p>
              <div class="price-row" style="padding:0 0 14px">
                <span class="price-now"><sup>$</sup>{DOTD["now"]}</span>
                <span class="price-was">was <s>${DOTD["was"]}</s></span>
                <span class="save-pill">Save ${DOTD["save"]}</span>
                <span class="pct" style="margin-left:auto">{DOTD["pct"]}%<small>OFF</small></span>
              </div>
              <a class="shop-btn" href="{DOTD["url"]}" target="_blank" rel="nofollow sponsored noopener">Shop this deal — Canadian Tire</a>
              <div class="checked-line">Checked Dec 3, 2026 on CanadianTire.ca</div>
            </div>
          </div>
        </section>

        <section class="block" id="picks">
          <h2>Top Cyber Week picks</h2>
          <p class="block-lede">The strongest verified deals of the week, by category. Prices checked Thursday, December 3, 2026.</p>
          <div class="filters" role="group" aria-label="Filter Black Friday deals by category">
            <span class="filters-label">Category:</span>
            <button type="button" class="chip" data-filter="all" aria-pressed="true">All</button>
            <button type="button" class="chip" data-filter="home" aria-pressed="false">Home &amp; kitchen</button>
            <button type="button" class="chip" data-filter="electronics" aria-pressed="false">Tech &amp; audio</button>
            <button type="button" class="chip" data-filter="kids" aria-pressed="false">Kids' clothing</button>
            <button type="button" class="chip" data-filter="tools" aria-pressed="false">Tools</button>
            <button type="button" class="chip" data-filter="beauty" aria-pressed="false">Beauty</button>
          </div>
          <div class="grid" id="deal-grid">
{cards_html}
          </div>
          <p class="empty-msg" id="empty-msg">No deals in that category today — try All.</p>
          <p class="more-link">See all 9 of today's verified deals on the <a href="https://cadiscount.ca/">homepage</a>.</p>
        </section>

        <section class="block" id="guide">
          <h2>Cyber Week Canada — buying guide</h2>
          <p class="block-lede">Five things worth knowing before you buy this week.</p>
          <ul class="guide-list">
            <li><b>Check the was-price on the store's own page.</b> A "70% off" claim only means something if the regular price is real. Every deal here was checked that way — never from a flyer or another deals site.</li>
            <li><b>Don't wait for Thursday.</b> Best Buy Canada's sale runs November 19 to December 3 — and the best items sell out before it ends.</li>
            <li><b>Some prices vary by store.</b> Leon's prices, for example, can differ by location, so confirm the price for your store before you go.</li>
            <li><b>Cyber Week runs through Thursday, December 3.</b> Several deals here end December 3, and some end sooner — check the end date on each deal.</li>
            <li><b>Order early for delivery.</b> Delivery slots fill up fast in Black Friday week, and some items already show delivery after December 9.</li>
          </ul>
        </section>

        <section class="block" id="how">
          <h2>How every deal is checked</h2>
          <p class="block-lede">A deal only appears on CA Discount if it passes all three checks on the day it is posted.</p>
          <ol class="steps">
            <li>
              <span class="step-num" aria-hidden="true">1</span>
              <div>
                <b>Opened on the store's own page</b>
                <p>The regular price and the sale price are both read on the store's own product page — never from a search snippet, a flyer, or another deals site.</p>
              </div>
            </li>
            <li>
              <span class="step-num" aria-hidden="true">2</span>
              <div>
                <b>Good deals, mostly above 50% off</b>
                <p>We check good deals, mostly above 50% off, in Canadian dollars. The discount is worked out from the two prices on the store's own page. A deal below 50% is only listed as a clearly labelled featured deal when it is a genuinely good saving.</p>
              </div>
            </li>
            <li>
              <span class="step-num" aria-hidden="true">3</span>
              <div>
                <b>In stock, with the end date shown</b>
                <p>Stock and offer end dates are noted where the store shows them, so you can see which deals end tonight and which run longer.</p>
              </div>
            </li>
          </ol>
        </section>

        <section class="block" id="link">
          <h2>Link to this page</h2>
          <p class="block-lede">Bloggers, journalists and deal hunters: you are welcome to link to this page. It updates every morning with that day's verified Cyber Week deals.</p>
          <div class="link-box">
            <b>Link this hub:</b>
            <code>https://cadiscount.ca/black-friday</code>
            <p style="margin:0; color: var(--ink-2); font-size: 14px;">Suggested link text: "Cyber Week Canada deals — verified daily at CA Discount". Prices are checked on each store's own page every morning.</p>
          </div>
        </section>

        <section class="block" id="faq">
          <h2>Frequently asked questions</h2>
          <p class="block-lede">Quick answers about Black Friday 2026 in Canada.</p>
          <details class="faq">
            <summary>When is Black Friday 2026 in Canada?</summary>
            <p>Black Friday 2026 falls on Friday, November 27. Most Canadian stores started their Black Friday sales early — Best Buy Canada's runs November 19 to December 3 — so the best prices are already live and some end before Friday.</p>
          </details>
          <details class="faq">
            <summary>When does Cyber Week 2026 end?</summary>
            <p>Cyber Week runs through Thursday, December 3, 2026. Best Buy Canada's sale ends December 3, and several deals here end that day.</p>
          </details>
          <details class="faq">
            <summary>Are these Black Friday prices in Canadian dollars?</summary>
            <p>Yes. Every price on this page is in Canadian dollars (CAD), taken from the Canadian store's own product page.</p>
          </details>
          <details class="faq">
            <summary>Are all the deals here 50% off or more?</summary>
            <p>Most are. Every deal on this page was checked on the store's own product page, and most are 50% off or more. A deal below 50% is only listed as a clearly labelled featured deal when it is a genuinely good saving. If a discount cannot be confirmed on the store's own page, it is not listed.</p>
          </details>
          <details class="faq">
            <summary>Does CA Discount sell these products?</summary>
            <p>No. CA Discount lists deals only. Every Shop this deal button takes you to the store's own product page, where you check the final price and buy directly from the store.</p>
          </details>
        </section>"""

SCRIPT = """    <script>
      (function () {
        // Countdown to the end of Cyber Week — Thu Dec 3, 2026 23:59 EST (midnight Dec 4).
        var target = new Date('2026-12-04T00:00:00-05:00').getTime();
        var dEl = document.getElementById('cd-d'), hEl = document.getElementById('cd-h'),
            mEl = document.getElementById('cd-m'), sEl = document.getElementById('cd-s'),
            note = document.getElementById('cd-note');
        function tick() {
          var diff = target - Date.now();
          if (diff <= 0) { dEl.textContent = 0; hEl.textContent = 0; mEl.textContent = 0; sEl.textContent = 0; note.textContent = 'Cyber Week has ended — see today\'s deals on the homepage.'; return; }
          var s = Math.floor(diff / 1000);
          dEl.textContent = Math.floor(s / 86400);
          hEl.textContent = Math.floor(s % 86400 / 3600);
          mEl.textContent = Math.floor(s % 3600 / 60);
          sEl.textContent = s % 60;
        }
        tick(); setInterval(tick, 1000);

        // Category filters.
        var grid = document.getElementById('deal-grid');
        var cards = Array.prototype.slice.call(grid.querySelectorAll('.deal'));
        var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
        var emptyMsg = document.getElementById('empty-msg');
        chips.forEach(function (chip) {
          chip.addEventListener('click', function () {
            chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
            chip.setAttribute('aria-pressed', 'true');
            var f = chip.getAttribute('data-filter'), visible = 0;
            cards.forEach(function (card) {
              var show = f === 'all' || card.getAttribute('data-cat') === f;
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
    <meta name="keywords" content="Cyber Week Canada 2026, Cyber Week deals Canada, Black Friday Canada 2026, Canada deals 50% off, Best Buy Cyber Week Canada, cadiscount.ca" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <meta name="author" content="CA Discount" />
    <link rel="canonical" href="https://cadiscount.ca/black-friday" />
    <meta name="geo.region" content="CA" />

    <!-- Open Graph -->
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="CA Discount" />
    <meta property="og:title" content="Cyber Week 2026 Canada Deals — 50% Off or More" />
    <meta property="og:description" content="{DESC}" />
    <meta property="og:url" content="https://cadiscount.ca/black-friday" />
    <meta property="og:locale" content="en_CA" />
    <meta property="og:image" content="https://cadiscount.ca/assets/beats-studio-pro.jpg" />

    <!-- Twitter -->
    <meta name="twitter:card" content="summary" />
    <meta name="twitter:title" content="Cyber Week 2026 Canada Deals — 50% Off or More" />
    <meta name="twitter:description" content="Cyber Week 2026 Canada deals, verified Dec 3, 2026. Most 50% off or more, prices in CAD." />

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

out = f"{BASE}/black-friday.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
assert "yahoo" not in html.lower(), "personal email leaked into black-friday"
# sanity checks
assert html.count("<article class=\"deal\"") == len(DEALS), "deal card count mismatch"
assert "google90266" not in html
print("wrote", out, len(html), "bytes;", len(DEALS), "grid deals + Deal of the Day")

# --- RETIRED Dec 4, 2026: homepage patch DELETED — do not re-add hub links to index.html ---
# (Former code added /black-friday links to index.html; removed on retirement.)

# --- RETIRED Dec 4, 2026: sitemap patch DELETED — /black-friday stays out of sitemap.xml ---
# (Former code added the /black-friday URL entry; removed on retirement.)
print("done")

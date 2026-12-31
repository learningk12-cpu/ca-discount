# CA Discount site — daily update notes

- `index.html` is rebuilt each morning from that day's deals and pushed to
  learningk12-cpu/ca-discount (main). Cloudflare Pages rebuilds automatically.
- `sitemap.xml` and `robots.txt` live at the repo root. Each morning, update
  the `<lastmod>` date in `sitemap.xml` to that day's date and push it with
  the new index.html, so Google sees the page as fresh daily.
- `page-2.html` is yesterday's deals as full deal cards (built by
  `build-page2.py` from the previous day's index.html), served at clean
  URL `/page-2`. Nothing is ever deleted: each morning, BEFORE overwriting
  index.html with the new day's deals, run `python3 build-page2.py` so
  page 2 shows yesterday's deals; the new homepage then shows today's.
  Keep the "Page 2" link in the homepage header + footer and in every
  standalone page's nav/footer, the pagination bar under the homepage
  grid (Page 1 — Today / Page 2 — Yesterday / Past deals), and
  `/page-2` in sitemap.xml (changefreq daily, priority 0.8, lastmod
  refreshed daily). The homepage pagination CSS (`.pagination`) must
  survive daily rebuilds — the build scripts start from the current
  index.html, so it carries over; if a rebuild ever drops it, re-run
  `patch-page2-homepage.py`.
- The homepage has a "More from CA Discount" section at the bottom (after
  the FAQ, before the footer) with two cards linking to `/groceries` and
  `/flights`, styled by the `.more-cards` / `.more-card` CSS in index.html.
  It contains no date strings, so the daily date replacements leave it
  alone — but it must survive daily rebuilds like the pagination bar: the
  build scripts start from the current index.html, so it carries over. If a
  rebuild ever drops it, restore it from the previous day's index.html
  (the section + its CSS) and re-push. Never restore index.html from a
  backup older than the section (Nov 28, 2026) without re-adding it.
- The homepage has a pinned OpenCare referral banner at the top (between
  the hero and the store filters, added Dec 1, 2026): two teeth-cleaning
  photos (assets/opencare-cleaning-1.jpg, assets/opencare-cleaning-2.jpg),
  "$125 Mastercard gift card for your first dentist visit", button linking
  to https://is.gd/TEsjzw, styled by the `.pinned-offer` CSS in index.html.
  Amount updated $150 -> $125 on Dec 29, 2026: Bilal's link page shows
  "$125 Mastercard gift card when you refer a friend" (receipt, reviewed
  within 3 business days); banner must match the linked page.
  It contains no date strings, so the daily date replacements leave it
  alone — but it must survive daily rebuilds like the pagination bar and
  the "More" section: the build scripts start from the current index.html,
  so it carries over. If a rebuild ever drops it, restore it from the
  previous day's index.html (the section + its CSS) and re-push, and
  re-push the two photos if they are missing from the repo.
- The homepage header menu links were removed Dec 1, 2026 at Bilal's
  request: the `<nav class="header-nav">` block (Today's deals, Page 2,
  Black Friday, How we check, FAQ, Past deals, Groceries, Flights,
  Contact) is gone from index.html; the CA Discount brand link stays.
  The `.header-nav` CSS rules remain in the style block, harmless, in
  case the menu is ever restored. The daily build scripts do not touch
  the header, so the removal survives rebuilds — but if index.html is
  ever restored from a backup older than Dec 1, 2026, remove the nav
  block again. The other pages (groceries, flights, contact, etc.) still
  have their header menus; Bilal has not asked to remove those.
- `google90266bb053b438fe.html` is the Google Search Console verification
  file at the repo root (added 2026-11-25, verified). Never delete it or
  the property loses verification. Daily rebuilds only replace index.html
  and sitemap.xml, so it is safe as long as nothing removes repo files.
- Cloudflare Web Analytics beacon is on every page, just before
  `</body>` (token 6fd00663df804e81abcd43672e27e187 — public by design,
  visible in page source). It reports visits, page views and referrers
  (TikTok / Google / direct) in the Cloudflare dashboard under Analytics
  &amp; Logs → Web Analytics. The beacon is also in the templates of
  build-about-privacy.py, build-archive.py, build-black-friday.py,
  build-contact.py and build-postadeal.py, so regenerated pages keep it.
  Daily index.html rebuilds start from the current index.html, which
  already has the beacon — check it is still there after each rebuild.
- `contact.html` is a standalone page (built by `build-contact.py`, reusing the
  homepage CSS). It is served at the clean URL `/contact`. Keep the Contact
  link in the homepage header and footer when rebuilding index.html, and keep
  `/contact` in sitemap.xml. The form posts to a Formspree endpoint — the
  endpoint ID in the form action must be the real one from Bilal's Formspree
  form, never a placeholder, before the form is presented as working.
- `about.html` and `privacy.html` are standalone pages (built by
  `build-about-privacy.py`, reusing the homepage CSS), served at clean URLs
  `/about` and `/privacy`. Keep the About and Privacy links in the homepage
  and contact page footers when rebuilding, and keep both URLs in sitemap.xml.
- `postadeal.html` is a standalone page (built by `build-postadeal.py`),
  served at clean URL `/postadeal`, with a deal-submission form (store,
  product, was/sale price, product link, optional name/email/notes). The
  homepage hero has a silver 3D "Post a deal" button (`.post-deal-btn` CSS in
  index.html — silver gradient, turns grey on hover, lifts on hover, presses
  on click, matching the Shop buttons) linking to `/postadeal`. Keep the
  button, its CSS, and the footer "Post a deal" links when rebuilding
  index.html, and keep `/postadeal` in sitemap.xml. Its form posts to the
  same Formspree endpoint as the contact form — still a placeholder until
  Bilal creates the Formspree form.
- `archive.html` is a standalone page (built by `build-archive.py`), served
  at clean URL `/archive`, listing every past deal grouped by date, newest
  first, as compact rows (store badge, name, was/now, % off, Shop link) —
  no photos, so it stays light. It covers Nov 20–25, 2026 (78 deals). Each
  morning, prepend that day's deals as a new date section at the top (edit
  build-archive.py's DAYS list and rebuild), and keep the "Past deals" link
  in the homepage header + footer and in every standalone page's nav/footer,
  plus `/archive` in sitemap.xml. Prices on the archive were correct on the
  day shown — many offers will have ended.
- `black-friday.html` was the Black Friday / Cyber Week hub (built by
  `build-black-friday.py`), served at clean URL `/black-friday`.
  **RETIRED Dec 4, 2026 at Bilal's choice (Wed Dec 2, 2026): Cyber Week ended
  Thu Dec 3, 2026. The page stays live at the same URL as a short "ended"
  notice ("Cyber Week has ended") with a silver button linking to the
  homepage for today's deals — no countdown, no deal grid, no Deal of the
  Day, no deal prices. The hub links were removed from every live page
  (index, groceries, flights, page-2) and from the build-script templates
  (build-flights.py, build-groceries.py), `/black-friday` was removed from
  sitemap.xml, and build-black-friday.py is neutralized (RETIRED header,
  exits immediately, homepage/sitemap patch steps deleted) so it can never
  rebuild the hub or re-add the links. Do NOT refresh the hub or re-add
  its links unless Bilal asks.**
- `groceries.html` is the daily Mississauga grocery deals page (built by
  `build-groceries.py`), served at clean URL `/groceries`: ONLY the single
  cheapest 454 g butter of the day (checked across stores, one butter only —
  never a multi-store butter table), then a mix of everything else from that
  flyer week (milk, eggs, chicken, produce, bread, cheese, etc.), plus a note
  when a price could not be verified. Each morning, refresh the
  CHEAPEST_BUTTER entry and the DEALS list with that day's verified flyer
  prices (edit the data in the build script, update DATE_ISO, DATE_LONG and
  DATE_SHORT, and FLYER_WEEK if the flyer week changed, and rebuild), and
  keep the Groceries links in the homepage header + footer and in every
  standalone page's nav/footer, plus `/groceries` in sitemap.xml (changefreq
  daily, priority 0.8). The build script's templates also carry the Groceries
  and Page 2 links, so regenerated contact/about/privacy/postadeal/archive/
  black-friday pages keep them. Every card shows a photo: representative
  product photos live in `assets-groceries/` (JPEG, max 800 px wide), named
  as the last field of each CHEAPEST_BUTTER/DEALS tuple and rendered by
  `butter_feature()`/`deal_card()` with a "representative photo" alt text and
  the same note in the page's Good-to-know box; new deals each morning need a
  new photo found by image search and pushed with groceries.html. Photos are
  also listed in the JSON-LD Product `image` field.
- `flights.html` is the cheap-flights page (built by `build-flights.py`),
  served at clean URL `/flights`: cheap round-trip flights from Toronto to
  Europe, NONSTOP and 1-STOP ONLY — nothing with 2 stops or more. All fares
  were verified Fri Nov 27, 2026 (cheapest cities from Google Flights
  Explore, each fare checked against the airline's bookable fare via Duffel):
  5 one-stop (Stockholm $509.32, Rome $554.72, Lisbon $572.29 from Billy
  Bishop, Paris $577.72, Berlin $578.02, all Icelandair via Reykjavík except
  Lisbon/Porter via Montréal) + 3 nonstop (Paris Delta $1,086.82, Lisbon Air
  Canada $1,176.52, Rome Air Canada $1,324.32). No nonstop exists for
  Stockholm or Berlin on those dates. Each card links to Google Flights for
  those exact dates — the site does not sell flights. Fares move fast
  (sometimes within hours), so the page goes stale quickly: refresh by
  re-running the Duffel searches for the same routes/dates (or new ones),
  editing the FLIGHTS list in the build script, and rebuilding + pushing.
  Keep the Flights links in the homepage header + footer and in every
  standalone page's nav/footer, plus `/flights` in sitemap.xml (changefreq
  daily, priority 0.8). All 5 standalone build templates carry the Flights
  link, so regenerated pages keep it. When fares change, update the
  descriptive text too — hero "from $…", meta/Twitter description, footer
  line, JSON-LD ItemList name and both FAQ answers must match the cards
  (Dec 4, 2026 cleanup fixed stale Dec 1/Dec 2 text: hero $612.19 → $614.09,
  checked Dec 3). Sitemap now lists 9 URLs (black-friday retired Dec 4);
  build-flights.py asserts were updated to 9.
- Never put Bilal's personal email (Yahoo) in any repo file or page. The
  contact page shows only contacts@cadiscount.ca.
- Only ever touch the ca-discount repo. Pushes use the GitHub PAT helper:
  `python3 ~/workspace/custom-connectors/custom.github/bin/github-pat.py upload <local-file> <repo-path> [message]`
- `how-we-check.html` and `deal-guide.html` are original-content pages
  (built by `build-content-pages.py`, added Dec 22, 2026 ahead of an
  AdSense application), served at `/how-we-check` and `/deal-guide`.
  Both are in sitemap.xml (11 URLs total; build-flights.py's sitemap
  assert updated to 11). Footer links "How we check deals" and
  "Deal guide" were added to every live page and to the standalone
  build-script templates (build-about-privacy, build-contact,
  build-postadeal, build-archive, build-groceries, build-flights);
  the homepage footer carries forward through daily rebuilds.
  Keep both pages, their footer links, and their sitemap entries.
- Featured Costco Mobility banner (added Dec 23, 2026, for that day's
  TikTok video — Bilal's rule: always update the site for every video):
  a `.pinned-offer` section directly below the pinned OpenCare banner
  (OpenCare stays first), "Costco Mobility Boxing Week: up to $300
  Costco Shop Card", four phone offers with conditions (return after
  2 years or pay to keep, top-tier plan extra, in-warehouse kiosk only,
  ends Dec 31, 2026), photo assets/costco-mobility-s26.jpg, button to
  https://mobility.costco.ca/pages/promotions?prov=ON. It contains the
  date "December 31, 2026" — daily date replacements must not mangle it
  (check after each rebuild). Homepage builds chain from the previous
  index.html so it carries forward; build-page2.py copies the whole
  homepage, so it also appears on /page-2 until expiry — acceptable.
  REMOVE the banner section (and its `.featured-phones`/`.featured-photo`
  CSS) in the Jan 1, 2027 build, or sooner if the offers end early.
- Featured Cineplex Holiday Gift Bundle banner (added Dec 24, 2026,
  for that day's TikTok video): a `.pinned-offer` section below the
  Costco Mobility banner, "Cineplex Holiday Gift Bundle: buy $50 gift
  card, get up to $63 in free coupons", conditions (single transaction
  by December 31, 2026, in theatre or cineplex.com only, coupons
  redeemable Jan 1-Mar 31, 2027, while supplies last), photo
  assets/cineplex-giftbundle.jpg, button to
  https://www.cineplex.com/promos/holidaygifting. It contains the
  date "December 31, 2026" — daily date replacements must not mangle
  it (check after each rebuild). Homepage builds chain from the
  previous index.html so it carries forward; build-page2.py copies
  the whole homepage, so it may also appear on /page-2 until expiry.
  REMOVE the banner section in the Jan 1, 2027 build, or sooner if
  the offer ends early.
- Featured No Frills grocery banner (added Dec 24, 2026, for that
  day's TikTok video): a `.pinned-offer` section below the Cineplex
  banner, "No Frills this week: eggs 30-pack $6.98, wings $3.49/lb",
  conditions (eggs PC Optimum price, flyer December 25 to
  December 31, 2026 — corrected Dec 29, 2026 from official flyer;
  banner originally said Dec 24-30), photo
  assets/nofrills-eggs.jpg (representative), button to
  https://cadiscount.ca/groceries. It contains the dates
  "December 31, 2026" — daily date replacements
  must not mangle them (check after each rebuild). Homepage builds
  chain from the previous index.html so it carries forward;
  build-page2.py may copy it to /page-2 until expiry.
  REMOVE the banner section in the Jan 1, 2027 build, or sooner
  if the flyer ends early.
- The Pita Land today-only banner (Dec 23, 2026 video) was removed
  Dec 24, 2026 in the same update that added the Cineplex banner;
  page-2 had no copy.
- Privacy page AdSense wording live Dec 24, 2026 (Bilal approved):
  /privacy "Last updated: December 24, 2026" with an "Advertising
  cookies" section disclosing Google AdSense / third-party vendors
  using cookies based on prior visits, with Google Ads Settings and
  aboutads.info opt-outs. The old "does not set advertising cookies"
  denial is removed. Wording is in both privacy.html and
  build-about-privacy.py (whose beacon f-string brace bug and missing
  Post-a-deal footer link were also fixed Dec 24) so rebuilds keep it.
  Do not restore the old denial — AdSense requires this disclosure.
- Featured Lisbon flight banner (added Dec 25, 2026, for that day's
  TikTok video): a `.pinned-offer` section below the No Frills banner,
  "Toronto to Lisbon $673.29 round trip on Porter", February 7–15, 2027
  (8 nights), from Billy Bishop (YTZ), 1 stop via Montreal, 11h55m out /
  13h45m back, Basic carry-on, no changes/refunds, nonstop $1,206 saves
  $532, photo assets/lisbon-flight.jpg (Wikimedia Commons stock),
  button to https://cadiscount.ca/flights. Fares move fast: the daily
  deals run MUST recheck this fare every morning and update the banner
  price/dates or REMOVE the banner when the fare changes or is gone.
  It contains the date string "February 7–15, 2027" (written with an
  &ndash; entity in index.html) - daily date replacements must not
  mangle it (check after each rebuild). Homepage builds chain from the
  previous index.html so it carries forward; build-page2.py may copy it
  to /page-2.

- Featured ASUS Chromebook banner (added Dec 26, 2026, for that day's
  TikTok video): a `.pinned-offer` section below the Lisbon banner,
  "ASUS Chromebook CM14 $249.98 at Walmart — 50% off" (was $499.98,
  Boxing Week, 4GB RAM/64GB/ChromeOS basic laptop), photo
  assets/walmart-asus-chromebook.jpg, button to the clean Walmart
  product URL (item 1VPZY3WPYHV1). No fixed end date was shown —
  the daily deals run MUST recheck the price/stock every morning and
  update or REMOVE the banner when the price changes, stock ends, or
  Boxing Week ends. It contains the date string "December 26, 2026" —
  daily date replacements must not mangle it (check after each
  rebuild). Homepage builds chain from the previous index.html so it
  carries forward; build-page2.py may copy it to /page-2.

- Featured Adidas Ice Dive banner (added Dec 26, 2026, for that day's
  TikTok video from Bilal's Walmart beauty gifts link): a `.pinned-offer`
  section SECOND, directly below pinned OpenCare (newest video banner
  goes second so TikTok traffic finds it first — Bilal can ask to move
  it), "Adidas Ice Dive Gift Set $9.99 at Walmart — 50% off"
  (was $19.98, 100 mL EDT + 250 mL shower gel, Boxing Week ends
  December 30, 2026), photo assets/walmart-adidas-ice-dive.jpg,
  button to clean Walmart product URL (item 6M66W9YZ4YW8, affiliate
  tags stripped). REMOVE in the Dec 31, 2026 build or sooner if price
  changes/stock ends. Protect date strings "December 30, 2026" and
  "December 26, 2026" from daily date replacements. Homepage builds
  chain forward; build-page2.py may copy it to /page-2.

- Featured One-Pan pan banner (added Dec 27, 2026, for that day's
  TikTok video from Bilal's Kitchen Stuff Plus link): a `.pinned-offer`
  section BELOW the Adidas banner (Adidas stays second until its
  Dec 30 expiry per Bilal), "One-Pan Deep Fry Pan with Steamer $39.19
  at Kitchen Stuff Plus — 51% off" (was $79.99, 10 in/26 cm/3.7 L
  Spice, steamer basket), photo assets/kitchenstuffplus-one-pan.jpg,
  button to clean Kitchen Stuff Plus product URL (9496). No fixed end
  date shown — daily deals run MUST recheck price/stock and update or
  REMOVE when price changes or stock ends. Protect date string
  "December 27, 2026" from daily date replacements. Homepage builds
  chain forward; build-page2.py may copy it to /page-2.

- Sitemap lastmod honesty (fixed Dec 26, 2026): only bump a page's
  `<lastmod>` when that page actually changed. Daily pages (/, /flights,
  /page-2, /archive) move daily; /groceries moves only on the weekly
  Thursday flyer update (Dec 24, 2026 flyer -> lastmod 2026-12-24, even
  though the homepage rebuilds daily); /privacy lastmod is 2026-12-24
  (AdSense wording change). Do not fake-freshen unchanged pages.

- Featured Dublin flight banner (added Dec 28, 2026, for that day's
  TikTok video): a `.pinned-offer` section BELOW the Adidas banner
  (Adidas stays second until its Dec 30 expiry per Bilal), above the
  One-Pan banner, "Toronto to Dublin $649.52 round trip on Icelandair",
  February 1–7, 2027 (6 nights), from Pearson (YYZ), 1 stop via
  Reykjavík, 9h35m out / 11h45m back, Economy Light carry-on, no
  changes/refunds, nonstop $923.52 saves $274, photo
  assets/dublin-flight.jpg (Wikimedia Commons stock, Ha'penny Bridge),
  button to https://cadiscount.ca/flights. Dublin card also added to
  build-flights.py FLIGHTS Dec 28, 2026 as cheapest card (9 cards:
  3 nonstop + 6 one-stop; hero/meta from $649.52) — daily deals run
  MUST include YYZ-DUB Feb 1–7, 2027 in its Duffel rechecks, update
  card+banner price/dates or REMOVE banner when fare changes/is gone.
  Lisbon banner tag changed to plain "Featured flight" Dec 28 (Dublin
  is cheapest now). Protect date strings "February 1–7, 2027" (written
  with &ndash; entity in index.html) and "December 28, 2026" from daily
  date replacements. Homepage builds chain forward; build-page2.py
  may copy it to /page-2.

- Featured eBay adidas mini ball banner (added Dec 28, 2026, for that
  day's TikTok video from Bilal's eBay link): a `.pinned-offer`
  section BELOW the Adidas Ice Dive banner (Adidas stays second until
  its Dec 30 expiry per Bilal), above the Dublin banner, "adidas
  Champions League Mini Ball $8.00 on eBay — 64% off" (list $22.00,
  brand new, free shipping in Canada, official adidas Canada eBay
  store, only 10 left at check), photo assets/ebay-adidas-miniball.jpg
  (exact model KE9770, retailer photo), button to clean eBay URL
  https://www.ebay.ca/itm/377670933254 (tracking params stripped).
  No fixed end date — daily deals run MUST recheck price/stock and
  update or REMOVE when price changes or stock ends. Protect date
  string "December 28, 2026" from daily date replacements. Homepage
  builds chain forward; build-page2.py may copy it to /page-2.
- Default social-share image (added Dec 29, 2026 SEO rotation):
  `assets/og-default.jpg` (1200x630 branded card, no date/price). The 9
  pages that had no og:image (flights, groceries, contact, about, privacy,
  archive, postadeal, how-we-check, deal-guide) now carry og:image +
  twitter summary_large_image pointing at it; the 7 build templates
  (build-about-privacy, build-archive, build-contact, build-content-pages,
  build-flights, build-groceries, build-postadeal) emit the same tags so
  rebuilds keep them. Homepage/page-2 keep their daily deal photo og:image.
  Do not delete assets/og-default.jpg from the repo.
- Featured SoftMoc Puma Speedcat banner (added Dec 29, 2026, for that
  day's TikTok video): a `.pinned-offer` section BELOW the Adidas Ice
  Dive banner (Adidas stays second until its Dec 30 expiry per Bilal),
  above the eBay mini ball banner, "Puma Speedcat Nova Ballet Flat
  $54.99 at SoftMoc — 50% off" (was $109.99, save $55, Black/Silver,
  women's sizes 6-10 listed, clearance while quantities last, may ship
  without original box, possible additional shipping fees), photo
  assets/softmoc-puma-speedcat.jpg, button to clean SoftMoc product URL
  (40834202). No fixed end date — daily deals run MUST recheck
  price/stock and update or REMOVE when price changes or stock ends.
  Protect date string "December 29, 2026" from daily date replacements.
  Homepage builds chain forward; build-page2.py may copy it to /page-2.

- Featured Best Buy Logitech MK270 banner (added Dec 30, 2026, for
  that day's TikTok video, Bilal approved below-50% deal): a
  `.pinned-offer` section BELOW the Adidas Ice Dive banner (Adidas
  stays second until its Dec 30 expiry per Bilal), above the Puma
  banner, "Logitech MK270 Wireless Keyboard & Mouse Combo $24.99
  at Best Buy — SAVE $10" (black, model 920-004536, USB receiver,
  sale ends December 31, 2026, online shipping only, no store
  pickup, below usual 50% bar — no % claim), photo
  assets/bestbuy-logitech-mk270.jpg (exact-model photo via Amazon
  media, not Best Buy listing photo), button to clean Best Buy
  product URL (10347500). REMOVE the banner section in the
  Jan 1, 2027 build, or sooner if price changes/stock ends.
  Protect date strings "December 31, 2026" and "December 30, 2026"
  from daily date replacements. Homepage builds chain forward;
  build-page2.py may copy it to /page-2.

- Featured eBay adidas Galaxy 7 pink banner (added Dec 31, 2026,
  for that day's TikTok video, Bilal picked pink): `.pinned-offer`
  section SECOND below pinned OpenCare (Adidas Ice Dive banner
  expired Dec 30 and was removed Dec 31 from homepage + /page-2),
  above Logitech banner, "adidas Galaxy 7 Women's Pink Runners
  $28.00 on eBay — 65% off" (list $80, Silver Violet/Lucid Pink,
  new with box, direct from adidas eBay store, select colour+size,
  check shipping at checkout, while stock lasts), photo
  assets/ebay-adidas-galaxy7-pink.jpg (exact pink variant listing
  image), button to clean eBay URL 377587793465. Daily recheck;
  REMOVE when price changes/pink stock ends. Protect date string
  "December 31, 2026" from daily replacements.

- DAILY BANNER CHECK (Bilal standing rule Dec 29, 2026: "Daily check
  all banner deals if they are not expired if expired remove banner"):
  every morning in the daily deals run, check EVERY featured banner
  below the pinned OpenCare banner — price/stock/end date on the
  store's own page, fare for flight banners (Duffel). Remove
  expired/out-of-stock/price-changed banners in that same build,
  including /page-2 copies; update the price when changed but still
  valid. Blocked check (Walmart robot-check, page won't load):
  corroborate on the store's own category/search/product data, never
  snippet prose alone; do not remove on a failed fetch alone when the
  last verified check is recent and the end date has not passed —
  flag it in the daily report instead. Keep order rules (Adidas Ice
  Dive second until Dec 30, 2026 expiry), protect banner date
  strings, OpenCare pinned stays unless its offer clearly ended.
  Report removals/updates in the daily deals list. This rule is also
  in the daily-canada-deals-8am job body and tiktok_deal_videos
  SKILL.md.

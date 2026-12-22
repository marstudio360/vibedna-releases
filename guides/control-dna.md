---
name: control-dna-install
description: Install Control Room DNA, the control app for your online business plus the readings that measure it. It runs on your own computer or server and opens on your phone and PC: a live view of who is on your site right now (a control room board in a terminal look, or an animated pixel-art store), a live feed of sales, taps on buy, payments opened and left, leads and ad visitors, a dashboard with your monthly goal, sales, ads, visitors and health, phone alerts, and an MCP so your AI reads the same numbers. Paste this file into your AI chat and ask it to install it. Your AI follows the steps below, shows every change first, and asks before it writes anything.
---

# Control Room DNA 3.2.0: install

Control Room DNA was called Control DNA until 2.0.0. Only the name you read changed: the folder `control-dna`, the Python package `controldna`, the home folder `~/.control-dna/`, the `CONTROL_DNA_*` names, the `control-dna` entry of your AI app, the tracker, the hooks and every address stay the same, so a copy you already set up keeps working as it is.

Control Room DNA 3.2.0 is the one app and the one MCP to see and run every business you have at once. Its first screen, **Businesses**, shows the money of today from all your businesses, the ad spend and the profit, then **your brands** (each of your stores with its own Meta ad account: tap one for its sales today and this month, its ads and its profit) and **one office per System you own** (Store, Ads, Social, Ebook, Music, Freelance, Affiliate, AI Company), each with the basic loop that System runs and its own numbers. The Ads office shows every ad of every brand with its spend today, over 7 days and this month, the purchases Meta credits to it and its profit, read from your own ad account. The Social office shows every account with its followers, follow-backs, work done, best source pages and posting calendar. The AI Company office is where your AI team works: who is at their desk, what each one is doing, and the questions that wait for you. Each business tells the app how it is doing with one command line (sections 20 and 21).

It is still the live room of your store: a control app for your online store plus the readings that measure it, in one package. The app runs on your own computer or server and opens on your phone and PC: a live view of who is on your site right now, in one of two skins (a control room board in a dark monospace look, or an animated pixel-art store), a live feed of sales, taps on buy, payments opened and left, leads, ad visitors and your own posted lines, a dashboard grouped the way an owner looks at a business (Vision, To look at, Sales, Ads, Visitors, Emails, Customers, Costs, Achievements, Health), a People tab that keeps one record per customer (what they bought, what they did, your notes, tags and follow-ups, saved segments and a CSV download), custom pages, and phone alerts. Its MCP server gives your AI 50 tools: it sees every business at once and gives a team a task, reads the same numbers, answers the same questions the same way every day (real sales next to ad spend, where buyers leave the payment, which version of a test wins, what happened to people who left an email, how a list mail did), keeps your own notes on each customer, and builds what you look at: the dashboard layout, number cards fed by any script, lines on the live feed, alert rules, the pages of the phone app and its look and skin.

It works on its own: no other tool, account or service of ours is needed, and no AI is needed to run the app. Everything it keeps lives in `~/.control-dna/` on your machine (change the folder with the `CONTROL_DNA_HOME` environment variable).

## What is in the package

53 files in one folder, `control-dna/`:

```
control-dna/
  INSTALL.md            this guide
  START_PROMPT.md       the prompts to paste into your AI
  VERSION               3.2.0
  requirements.txt      the mcp package for the MCP server
  server.py             the MCP server (50 tools)
  license_gate.py       the licence check
  controldna/           the app and the readings (Python standard library only)
    __init__.py  __main__.py  app.py  auth.py  builder.py  businesses.py  collect.py  config.py  crm.py  demo.py  icons.py
    license.py  live.py  measure.py  push.py  readers.py  rules.py  sources.py  store.py  worker.py
    web/                index.html  biz.js (the Businesses home)  world.js (the offices, drawn in code)  store.js (the live data
                        and the pixel skin)  term.js (the terminal skin)  sw.js  t.js  sprites.png
  tests/                cdna_case.py and 17 test files (run them with python -m unittest discover -s tests)
  tools/pay_robot.py    the payment robot (section 13)
```

## 1. What you need

- Python 3.10 or newer. The app and the readings use only the Python standard library.
- For your AI to use it: `pip install -r requirements.txt` (the `mcp` package, version 1).
- For phone alerts: `pip install pywebpush`, and the app on an https address (section 10).
- To count visits from your real site and to receive sales from your shop: the app reachable at a public https address (section 10 has the two ways). Without one you can still look at the demo, read Stripe and Meta, add sales by hand, and use every reading on your own database (section 8).
- Optional: a Stripe account (sales), a Meta ad account (ad spend), your own database with `events`, `purchases` and `mail_log` tables (section 8).
- For the payment robot only: `pip install playwright`, then `python -m playwright install chromium webkit`.

## 2. Install

Unzip the folder anywhere. Then, from inside it:

```
pip install -r requirements.txt
pip install pywebpush            (only if you want phone alerts)
```

## Licence key

Control Room DNA needs your licence key to run. It starts with `vbd_`, it arrived in your purchase email from Vibedna and it is in your library at https://vibedna.ai/library . With a membership, the membership key works while the plan is active.

Type it yourself, never into a chat: open the keys file `~/.control-dna/.env` (step 3 creates it) and add the line `VIBEDNA_LICENSE_KEY=` followed by your key. For your AI to use the tools, the same variable goes in the `env` of the `control-dna` entry (section 11).

What the check does: it sends the key, the product name and a 16 character machine id (a one-way hash of the computer's name, system and network card number) to `https://vibedna.ai/api/license/validate`, and keeps the signed answer in `~/.vibedna/license_permits.json`. It asks again every 12 hours while online; offline the app keeps working until that answer expires (about a year for a key bought once, about three days for a membership key). Without a valid key neither the app nor a tool runs, and both say where the key goes.

## 3. First run with the demo

```
python -m controldna setup
python -m controldna demo
python -m controldna run
```

`setup` writes the keys file `~/.control-dna/.env` (with fresh secrets for the login cookie, the hashing and the hooks) and asks you for a PIN. It never prints a key. The first setup of a new home folder opens the app in the terminal skin; a home folder set up before 2.1.0 keeps the pixel store it had (section 4 has both). Without a keyboard, give the PIN with `--pin` or the `CONTROL_DNA_PIN` environment variable.

`demo` fills the database with a sample business: 30 days of visits and sales, card and PayPal payments, an A/B test of the checkout, sample ad spend per day, and right now visitors in every room, a sale from an ad, a payment form that did not load, a lead and someone who tapped buy and left. The People tab gets sample customers too (addresses ending in `@mail.invalid`): repeat buyers, buyers, leads and people who left at the payment, with notes, tags, follow-ups and four saved segments. The sample addresses are kept in full; your own data keeps only a masked form unless you turn full addresses on (section 19). The Businesses home gets all five kinds of business and a second store, the Candle Store, beside the first (six businesses), with small, uneven numbers of a young business (the store's two sales of today, 58.00, one candle at 18.00, a few ebook sales, a little music money, no freelance payment today, two affiliate commissions), each with its sample AI team at work (the teams the AI Company System gives each business), questions that wait, and the Ads, Social and AI Company engines. The Social System gets three sample accounts (`candlestore.sample` running, `ebookhouse.sample` coming back after a pause, `musiclabel.sample` paused) with 30 days of followers and a short posting calendar, so its page shows full. A business that already reports on its own keeps its report. Every sample row is marked. Remove it any time with `python -m controldna demo --remove`; your own data is never touched. Run `demo` again to refresh the visitors that are "on the site now" (they leave after 10 minutes, like real ones).

`run` starts the app and prints its address. Open `http://127.0.0.1:8787` on the same computer and enter your PIN. Five wrong PINs lock logins from that address for 15 minutes. Stop the app with Ctrl+C.

Useful `setup` options (run it again any time; it never replaces a key that is already there):

| Option | What it sets |
|---|---|
| `--name "Linen Co"` | the business name on the page, the store sign and the alerts |
| `--currency EUR` | the currency of your totals (default USD). Sales in another currency are kept but not added |
| `--goal 3000` | the monthly profit goal of the Vision cards (default 2000) |
| `--origin https://yourshop.com` | your site address, so only your site can send visits (repeat for more) |
| `--port 8787` | the port |
| `--lan on` | phones on the same Wi-Fi can open the app (section 9) |
| `--pin 1234` | a new PIN |

The time zone for day totals is taken from this computer at the first setup. Your AI changes it and the rest with `set_business`, and the name, colour, sign, icon and skin with `set_look` (section 11).

## 4. The app

Five kinds of tab, at the bottom on a phone and at the top on a computer:

- **Businesses** (the first screen): the money of today from all businesses, the ad spend, the profit, how many businesses run, one card per business with its office live, and the engines. Tap a business for its office big, its money today and this week, the questions that wait, a task for its team and its feed. The store's page also shows the store live (on the site now, taps on buy, sales and buyers today) with one tap to the Live, People and Dashboard tabs (section 20).
- **Live**: who is on the site, room by room, and what they are doing, and the live feed, filterable by kind: sales, checkouts, leads, ad visitors, alerts, and every kind of line you or your scripts post.
- **Dashboard**: the groups Vision (month, week and day goal, sales totals), To look at (what needs you now), Sales (per day, against ad spend, key numbers, by product, latest, where buyers stop, card against PayPal, the running A/B test with its verdict), Ads, Visitors (per day, sources, top pages, countries and devices, path to the payment, who opened the payment and left), Emails (leads, mails sent), Customers (customers, best customers, follow-ups), Costs, Achievements and Health (connections, phone alerts, alert rules). A group with no data yet still shows, with zeros and what to connect to fill it; nothing is invented.
- **People**: everyone your business knows, one record per person, with a search, stage chips, filters, saved segments, a CSV download, the follow-ups due, and a page for each person with the timeline, your notes, tags and follow-up (section 19).
- **Your pages**: up to 6 tabs your AI makes with `app_page`, each with its own cards and a feed filtered to what matters there.

**The two skins.** The live view and every card come in two looks, with the same information in both:

- **terminal**: a control room board in a dark monospace look, with your accent colour as the highlight. Each room is a panel with its name and how many are in it; each visitor is a line with a short tag and what they are doing, and it moves from panel to panel when they change page. A status line on top has the day's numbers. A log under the panels types each event as it happens: who came in and from where (a visitor from an ad is marked AD), who moved to which room, who left, each sale with its amount, and a payment problem as an alarm. A sale also flashes the payment panel and shows the amount there; a payment form that did not load turns the payment panel red. The dashboard, the feed and your pages take the same look: monospace headings, hairline boxes, square corners.
- **pixel**: the animated pixel-art store, with people walking from room to room, the sources strip, coins on a sale.

The app's skin is set for every device with `set_look(skin="terminal")` or `set_look(skin="pixel")`. The two buttons at the top right of the app switch the skin on that device only; the device keeps its pick until the app's skin is changed again with `set_look`, and then follows it. Both skins load as fast; with reduced motion turned on in the device settings, the board updates without moving.

The numbers of the dashboard come from the app's own data (its tracker, its Stripe and Meta readers, the hooks). The cards drawn from the readings (where buyers stop, card against PayPal, A/B test, mails sent) follow the data source of section 8. The dashboard is rebuilt every 10 minutes and within seconds of a sale; the live picture every minute and within seconds of an event.

## 5. The rooms of the store

The store has six rooms (six panels in the terminal skin): the ad page, the entrance, the shop, the tools, the library and the payment. Each visitor stands in the room of the page they are on. The default rules:

| Room | Pages (path starts with) |
|---|---|
| Ad page | `/go`, `/lp`, `/landing`, `/offer` |
| Shop | `/store`, `/shop`, `/pricing`, `/products`, `/collections`, `/cart` |
| Tools | `/tools`, `/app`, `/studio`, `/free`, `/guides`, `/blog` |
| Library | `/library`, `/login`, `/signin`, `/auth`, `/account`, `/downloads` |
| Payment | any path with `thank`, `checkout`, `success` or `order-complete`, and anyone whose payment window is open |
| Entrance | every other page |

Change them to your own pages with `set_business(rooms=...)`: one pattern per room, plain names for pages (`{"/pricing": "the plans"}`) and the labels written on the rooms.

## 6. Connect your site

Paste this line on every page of your site, before `</body>`, with your app's public address (section 10):

```html
<script src="https://YOUR-APP-ADDRESS/t.js" defer></script>
```

It sends a page view for every page (single page apps included). It keeps a random visitor id in the browser's storage; it sets no cookie and sends no name or address. Then:

- **Buy buttons**: add `data-buy` to anything that starts a purchase, for example `<a href="/checkout/shirt" data-buy="shirt">Buy</a>`. A tap counts as "tapped buy".
- **Lead forms**: add `data-lead` to a form that has an email field, for example `<form data-lead="newsletter">`. The email is stored only as a salted hash and a masked form (`ma***@gmail.com`), never in full, unless you turn that on.
- **Payment steps** (your site or your AI adds these where the payment happens): `controlDNA("pay_open", {slug: "shirt"})` when the payment window opens, `controlDNA("pay_ready")` when the card form has loaded, `controlDNA("pay_touch")` at the first tap inside it, `controlDNA("pay_fail")` when it did not load, `controlDNA("pay_close")` when the buyer closes it, `controlDNA("paypal_open")`, `controlDNA("paypal_cancel")` and `controlDNA("paypal_paid")` for PayPal, and `controlDNA("purchase_return")` on the thank-you page. A lead can also be sent by code: `controlDNA("lead", {email, source: "newsletter"})`. The more steps your site tells, the finer `payment_dropoff` and `payment_trails` can say where each buyer stopped.
- **A/B tests**: once your site has chosen the version a visitor sees, call `controlDNA.ab("checkout", "b")`. Every event after it carries the version, and `ab_test("checkout")` and the dashboard's A/B card compare the versions.
- **Tie each sale to its visit**: pass `controlDNA.vid` to your checkout (as `client_reference_id` in Stripe Checkout, or as `visitor_id` in the sale hook). Without it, a sale is tied to the visitor who came back from paying within 15 minutes.
- **Your own browser**: open any page of your site once with `?cdna_owner=1` at the end of the address. That browser's visits then show as yours and never count. `?cdna_owner=0` undoes it.

Ad tags are read from the address (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `fbclid`). A Meta ad link should carry `utm_source=meta&utm_medium=paid` (Meta adds `fbclid` by itself).

The country comes from the `CF-IPCountry` (Cloudflare) or `X-Vercel-IP-Country` header when the app sits behind one of them; otherwise it stays empty. The visitor's IP address is never stored: only a salted hash of it.

What is left out of every number: robots (the tracker's own check, square windows of datacenter crawlers, bare headless browsers), your own visits, and the review robots ad platforms send to check an ad (clicks with their window sizes, clicks within a minute of one, and, when you set where your ads run with `set_business(ad_countries=["US","CA"])`, ad clicks from other countries).

## 7. Connect sales and ads

Use one way per shop: the same sale read from Stripe and also sent to the hook would count twice.

**Stripe.** Create a restricted key in the Stripe dashboard (Developers, API keys, Create restricted key) with Read access to Charges, Checkout Sessions and PaymentIntents (and Subscriptions and Invoices, if you sell plans: `mail_campaign` lists new subscriptions and `sales_patterns` counts plan payments per campaign), and nothing else. Write it in `~/.control-dna/.env` as `STRIPE_KEY=rk_live_...`, then restart the app. The app reads paid charges every 5 minutes (the last 30 days the first time, then the last 2 days again so a refund lowers the amount). The money is what was captured minus what was refunded. Test mode charges are kept as tests and never count. Checkout Sessions add the product name and the visitor id; `payment_trails` uses the same key to show what Stripe recorded for each payment someone opened (email typed, a payment tried, declined by the bank and why).

**Any shop or automation: the sale hook.** Send each paid order to the app:

```
curl -X POST https://YOUR-APP-ADDRESS/hook/sale \
  -H "Content-Type: application/json" \
  -H "X-Control-DNA-Secret: THE-VALUE-OF-CONTROL_DNA_HOOK_SECRET" \
  -d '{"amount": 49.00, "currency": "USD", "product": "Linen shirt", "email": "buyer@example.com", "order_id": "1001", "visitor_id": "optional"}'
```

The secret is `CONTROL_DNA_HOOK_SECRET` in your keys file. `amount_cents` works instead of `amount`. The same `order_id` sent again updates the amount instead of adding a sale. Add `"test": true` for a test order.

**By hand.** Your AI can add a sale with `report_sale`.

**The money rule.** Only amounts really charged count. A test order, a sale from one of your own addresses (`set_business(own_emails=[...])`) and an address that matches the test patterns (`@example.com`, `+test`, `@test.`) never count.

**Meta ads.** Write in `~/.control-dna/.env`:

```
META_TOKEN=your Marketing API token with ads_read
META_AD_ACCOUNT=act_1234567890
META_API_VERSION=v21.0
```

Restart the app. It reads the spend, views and clicks every 10 minutes: today, this week, 7 and 30 days, this month, each day of the last 30, the running campaigns and each ad of the last 7 days. The readings (`sales_by_day`, `sales_patterns`, `ad_health`) use the same token for their deeper reads. Days are the ad account's own days, and the app's spend is read in the ad account's currency (set the app to the same currency). If Meta retires the API version, write a newer one in `META_API_VERSION`.

## 8. Data sources for the readings

The readings (`sales_by_day`, `sales_patterns`, `ad_health`, `payment_dropoff`, `payment_trails`, `payment_rails`, `ab_test`, `product_ladder`, `email_leads`, `mail_campaign`, `buyer`, `who_is_here`, `support_inbox`) read through one data layer with two sources:

- **local** (the default): the app's own database, filled by its tracker, its Stripe reader and its hooks. Nothing else to set up.
- **database** (opt in): your own `events`, `purchases` and `mail_log` tables over their REST interface (Supabase, or any PostgREST address). Use it when your store already writes those tables.

When no source is chosen, the database source is used as soon as `SUPABASE_URL` and `SUPABASE_KEY` are set, and the local source otherwise. `setup_status` and `set_data_source` say which source is in use, why, and for every reading whether it works now or what it needs.

| Reading | local source | database source |
|---|---|---|
| `sales_by_day`, `sales_patterns` | works (Meta ads add spend, countries and ages) | works |
| `payment_dropoff`, `payment_trails`, `payment_rails`, `ab_test`, `product_ladder`, `buyer`, `who_is_here` | works | works |
| `email_leads` | works; mails sent, opens and clicks are unknown | works |
| `ad_health` | needs Meta ads | needs Meta ads |
| `mail_campaign`, `support_inbox` | needs the database source | works (with a `mail_log` table; `support_inbox` with your table of received mails) |

A reading whose source is not connected answers in plain words what it needs; it never shows a zero as if it were measured.

The People tab and the CRM tools (section 19) read the store's side of each person through this same layer, in small bounded requests: the purchases whole, and the events table only by kind and a few days at a time (section 19, What the People tab asks of your database). Your own notes, tags, follow-ups and segments always live in the app's own database, whichever source is chosen, and nothing is written to your tables.

On the local source the readings count money in your business currency; on the database source they count it in US dollars and convert the ad account's spend, as the tables' amounts are read.

### Where the settings go

Every setting has one name. Write it in one of these places; the first one that has it wins:

1. **The keys file** `~/.control-dna/.env` (or the environment the app and the MCP server start with), with the name in capitals: `SUPABASE_URL=https://YOUR-PROJECT.supabase.co`. A list is comma separated or JSON on one line; an object is JSON on one line: `ACCESS_LOOKUP=[{"label": "plan", "table": "subscriptions", ...}]`. Keys (`SUPABASE_KEY`, `META_TOKEN`, `STRIPE_KEY`, `RESEND_KEY`) go only here.
2. **The settings store**, through your AI: `set_data_source(source="database", settings={"thankyou_prefix": "/library", "utc_offset_hours": -3})`. Every setting except the keys.
3. **The old Measure DNA names**, read so an owner of Measure DNA moves with no rework: `MEASURE_` plus the name in capitals in the environment (`MEASURE_SUPABASE_URL`), then `~/.measure-dna/config.json` (or `$MEASURE_DNA_HOME/config.json`) with the names as written below. A config.json that is not valid JSON stops the readings with a sentence that names the file, so a typo never gives you silent wrong numbers.

### Every setting

| Setting (keys file name) | Default | What it is |
|---|---|---|
| `data_source` (`DATA_SOURCE`) | chosen as above | `local` or `database` |
| `supabase_url` (`SUPABASE_URL`) | none | your Supabase project URL, or any PostgREST address |
| `supabase_key` (`SUPABASE_KEY`) | none | a key that can read the tables (the service role key on Supabase). Control Room DNA only reads with it |
| `schema` (`SCHEMA`) | `public` | the database schema that holds the tables |
| `events_table`, `purchases_table`, `mail_log_table` | `events`, `purchases`, `mail_log` | the table names |
| `utc_offset_hours` (`UTC_OFFSET_HOURS`) | the business time zone (`set_business`) | the time zone of day totals for the readings, like `-3` |
| `thankyou_prefix` (`THANKYOU_PREFIX`) | `/next/` | the path buyers reach after paying, like `/library` (database source) |
| `buy_steps` (`BUY_STEPS`) | `["buy_tap"]` | the funnel steps that mean "tapped buy" (database source) |
| `offer_window_steps` (`OFFER_WINDOW_STEPS`) | `["premodal_open"]` | the funnel steps that mean an offer window opened between the buy button and the payment; whoever leaves there is counted as "left at the offer window" (database source) |
| `test_email_patterns` (`TEST_EMAIL_PATTERNS`) | none | parts of emails you test with, as regular expressions, like `["\\+test@", "@example\\.com$"]` |
| `test_query_markers` (`TEST_QUERY_MARKERS`) | `["test-run", "test=1"]` | text in a visit's address that marks a test visit (database source) |
| `test_raw_flags` (`TEST_RAW_FLAGS`) | none | extra keys of an event's `raw` that mark a test when true; `raw.bot` and `raw.test` always count as tests (database source) |
| `mail_log_ignore_campaigns` (`MAIL_LOG_IGNORE_CAMPAIGNS`) | `["owner-alert"]` | mail campaigns that are not sent to customers, left out of `email_leads` and the Mails card |
| `identity_raw_keys` (`IDENTITY_RAW_KEYS`) | `["email"]` | keys of a page view's `raw` that carry the signed-in person's email (`who_is_here`) |
| `access_lookup` (`ACCESS_LOOKUP`) | none | where each person's plans, passes or memberships live (see below) |
| `access_labels` (`ACCESS_LABELS`) | none | plain names for product ids, like `{"pro_month": "Pro plan, monthly"}` |
| `inbox` (`INBOX`) | `{"table": "inbound_emails", "from": "from_email", "subject": "subject", "body": "text_body", "at": "received_at", "category": "category", "status": "ai_action", "summary": "ai_summary"}` | your table of received mails and its column names (`support_inbox`); give only the names that differ |
| `own_domains` (`OWN_DOMAINS`) | none | your own mail domains, so `support_inbox` marks mails from them |
| `meta_token`, `meta_ad_account` (`META_TOKEN`, `META_AD_ACCOUNT`) | none | the Meta Marketing API token with ads_read and the ad account id (section 7) |
| `meta_usd_rate` (`META_USD_RATE`) | none | only if the ad account is not in the readings' currency: how many units of its currency make one US dollar. Without it, today's rate is read from a public exchange rate service |
| `stripe_key` (`STRIPE_KEY`) | none | the Stripe key of section 7 |
| `stripe_vid_metadata_key` (`STRIPE_VID_METADATA_KEY`) | `vid` | the metadata key your store writes on each Checkout Session with the visitor id (the `client_reference_id` is read too) |
| `resend_key`, `resend_audience` (`RESEND_KEY`, `RESEND_AUDIENCE`) | none | your Resend key and audience id, so `email_leads` says whether each lead is on your list |
| `crm_events_days` (`CRM_EVENTS_DAYS`) | `90` | how many days of payment steps and signed-in visits the People list reads from the events table (7 to 400). Someone who opened the payment longer ago than this is not listed as "opened the payment"; their own page still shows it |

Each `access_lookup` entry reads one table: `label` (the word shown before the result, like `plan`), `table`, `select` (the columns, like `product_id,status`), `filter` (PostgREST filters, like `{"status": "eq.active"}`), `show` (the columns printed for each row, through `access_labels`), and either `email_column` (default `email`) when the rows carry the person's email, or `user`: `{"table", "id_column", "email_column", "fk"}` when the rows point at a user id.

### The tables the database source reads

- `events`: `occurred_at`, `type` (`pageview`, `funnel`, `lead`, `email.sent`, `email.opened`, `email.clicked`), `link`, `recipient` (the visitor id, or the email for mail rows), `subject`, `raw` (JSON: `vid`, `step`, `ab`, `ua`, `device`, `os`, `browser`, `city`, `country`, `ip`, `q`, `src`, `campaign`, `source`).
- `purchases`: `created_at`, `product_id`, `amount_cents`, `currency`, `buyer_email`, `came_from` (JSON: `src`, `vid`, `visits`, `label`).
- `mail_log`: `email`, `campaign`, `step`, `sent_at`, `meta`.

Give the `events` table an index on `(type, occurred_at)`. The readings read events one type at a time, in time order, a thousand rows per page, paging by time and never by row offset; with that index every page comes straight from the index:

```sql
create index if not exists events_type_occurred_at on events (type, occurred_at);
```

For `mail_campaign` to count site visits from a mail, the mail's links should carry the campaign name in the address (for example `?utm_campaign=<campaign>`).

A complete keys file for the database source:

```
SUPABASE_URL=https://YOUR-PROJECT.supabase.co
SUPABASE_KEY=YOUR-SERVICE-ROLE-KEY
DATA_SOURCE=database
THANKYOU_PREFIX=/library
UTC_OFFSET_HOURS=-3
TEST_EMAIL_PATTERNS=\+test@,@example\.com$
ACCESS_LOOKUP=[{"label": "plan", "table": "subscriptions", "select": "product_id,status", "filter": {"status": "eq.active"}, "show": ["product_id"], "user": {"table": "users", "id_column": "id", "email_column": "email", "fk": "user_id"}}]
ACCESS_LABELS={"pro_month": "Pro plan, monthly"}
```

## 9. Open it on your phone on the same Wi-Fi

Run `python -m controldna setup --lan on` and restart the app. It prints a second address, like `http://192.168.1.20:8787`: open it on the phone (Windows may ask once to allow Python on private networks). On the Wi-Fi the page and the live store work over plain http. Installing it as an app on the home screen and phone alerts need https (section 10).

## 10. Phone alerts and a public address

Alerts arrive for a sale (with where the buyer came from), a new lead, a visitor who tapped buy and left (30 minutes after their last step), a payment form that did not load, each of your alert rules, and any feed line posted with an alert. The first time the app runs it only learns what is already there, so old events never alert; after that nothing alerts twice.

What alerts need:

1. The `pywebpush` package on the computer that runs the app (`pip install pywebpush`). Without it the app runs normally and the Phone alerts card says how to turn them on.
2. The app open on the phone from an **https** address. Browsers only allow alerts on https. The same address is what your site's tracker and the hooks use.
3. The app running: alerts and alert rules are checked by the app, so the computer must stay on.
4. On iPhone (iOS 16.4 or newer): open the https address in Safari, tap Share, Add to Home Screen, open the app from the home screen, then tap Turn on alerts here. On Android: Chrome, then Turn on alerts here, and Install app from the menu for the home screen.

Two ways to get an https address:

- **Your own domain with a reverse proxy.** On a server (or a computer that stays on) with a domain pointing to it, a reverse proxy such as Caddy gets the certificate by itself. This Caddyfile is enough, and the app keeps listening only on 127.0.0.1:

  ```
  control.yourshop.com {
      reverse_proxy 127.0.0.1:8787
  }
  ```
- **A free tunnel.** Cloudflare Tunnel: `cloudflared tunnel --url http://127.0.0.1:8787` prints an https address at once with no account, but that address changes every time the tunnel starts, so the snippet on your site would change too. For a fixed address, use a named Cloudflare Tunnel on your own domain (free Cloudflare account), or Tailscale Funnel (free Tailscale account, fixed `*.ts.net` address).

**Behind your own reverse proxy, under a path.** To serve the app at an address like `https://yourshop.com/crm/` next to another site, write the path in the keys file as `BASE_PATH=/crm` (with or without the slashes at the ends; letters, digits and `- _ . ~` only) and restart the app. Every address the app's pages, its install manifest, its alerts, the tracker line and the CSV download use is then under `/crm/`, and the login cookie is `cdna_crm`, kept to `/crm/` only, so it never mixes with another app on the same host. The proxy may strip the path or pass it on; both work, and the tracker and the three hooks answer at both addresses. With Caddy (it strips the path):

```
handle_path /crm/* {
    reverse_proxy 127.0.0.1:8787
}
```

With nginx (the slash after the port strips the path):

```
location /crm/ { proxy_pass http://127.0.0.1:8787/; proxy_set_header X-Forwarded-Proto $scheme; }
```

Save the public address as the site's address (`set_business(public_url="https://yourshop.com")`): the app adds the path itself. Whatever login your proxy adds in front, the app's own PIN still applies behind it, unless you set the next setting. Leave `BASE_PATH` empty to serve the app at the root, as before.

**Behind your own login.** When your business already has a login in front of the app (your proxy checks who someone is before it lets them through), the app can skip its PIN for them: write a long random value in the keys file as `PROXY_AUTH_SECRET=` (24 characters or more; the app will not start with a shorter one), and have the proxy add the header `X-Control-DNA-Proxy` with that same value after its own login. Use it only when the proxy also removes that header from every request that comes from outside, so nobody can send it themselves. A request with a wrong value is treated as a wrong PIN and counts toward the lockout. The tracker and the three hooks work as before, with their own secret. With Caddy, inside the `handle_path` of the app, after your login (here `SECRET` is an environment variable of Caddy holding the same value):

```
request_header -X-Control-DNA-Proxy
reverse_proxy 127.0.0.1:8787 {
    header_up X-Control-DNA-Proxy {env.SECRET}
}
```

With nginx, inside the `location` of the app, after your login (`proxy_set_header` replaces whatever the visitor sent):

```
proxy_set_header X-Control-DNA-Proxy "the same value as PROXY_AUTH_SECRET";
proxy_pass http://127.0.0.1:8787/;
```

Without a login of your own in front of the app, `PROXY_AUTH_SECRET` must stay empty.

Then tell the app its address, so the snippet, the hooks and the alerts use it: ask your AI to run `set_business(public_url="https://control.yourshop.com")`. Behind a proxy or tunnel that says the visit came over https (`X-Forwarded-Proto`), the login cookie is marked secure. Every login then reaches the app from the proxy's own address, so five wrong PINs lock logins for everyone for 15 minutes. Apple's push service asks for a contact address: set yours with `set_business(alert_email="you@yourshop.com")`.

## 11. Add it to your AI

Any AI app that runs MCP servers. The server is one file, started with Python:

```json
{
  "mcpServers": {
    "control-dna": {
      "command": "python",
      "args": ["/full/path/to/control-dna/server.py"],
      "env": { "VIBEDNA_LICENSE_KEY": "" }
    }
  }
}
```

Type your licence key between the empty quotes yourself (never into a chat). If your keys file is not in `~/.control-dna/`, add `"CONTROL_DNA_HOME": "/that/folder"` to the same `env`. The AI team settings (`AI_COMPANY_HOME`, `AI_COMPANY_OUT`, `AI_COMPANY_ENGINE`, `AI_COMPANY_APP_URL`, section 20) go in the keys file, where the app and the tools both read them. Restart the AI app, then ask your AI to run `setup_status`. Without an AI app every tool also runs from the command line and prints JSON, for example `python server.py --ask today` or `python server.py --ask payment_dropoff days=7`.

The 50 tools:

| Tool | Answers or does |
|---|---|
| `businesses_overview` | every business at once: money of today from all of them, ad spend, profit, how many run, who of each AI team is at work, questions waiting |
| `business_detail` | one business or engine: status, money today and this week, every employee and what each is doing, its feed; for the store also the store live |
| `business_report` | a business, its Director or a script tells the app its status, what it just did and its number; with `kind` and `name` it opens another business of a kind (section 20) |
| `team_task` | puts a task (title, done when, purpose) first on a business's AI team board, through the AI Company engine; nothing is sent, published or spent |
| `brands_overview` | every brand with its sales today and this month, its ad spend, the purchases Meta credits to its ads, the profit of its ads and the brand's profit, and the Systems you own |
| `brand_ads` | every ad of one brand from its own ad account: status, spend today, 7 days and this month, purchases, their value and profit; read only |
| `set_brand` | adds a brand or gives one its name, Meta ad account and the keys-file line of its token; or takes a brand off |
| `systems_owned` | the Systems you own, so the home shows only their offices |
| `setup_status` | what is set up and connected (names only, never a key), whether the app runs, which source every reading uses and whether it works, what is left to do |
| `set_business` | goal, site origins, rooms, currency, time zone, public address, your own emails, ad countries, alert contact, keeping full emails |
| `set_look` | the business name, accent colour, store sign text, app icon (shop, bag, chart, star, cup, bolt) and skin (terminal or pixel) |
| `set_data_source` | the readings' source (local or database) and their settings; shows every setting and where it came from |
| `tracker_snippet` | the line for your site, buy buttons, lead forms, payment steps, A/B tags and the three hooks |
| `app_address` | where to open the app |
| `today` | today's sales, visitors, taps on buy, people on the site, ad spend and profit |
| `who_is_here` | everyone on the site now and whoever tapped buy in the last 3 hours, your own visits marked, and who they are when known |
| `activity` | the live feed of the last 24 hours, by kind |
| `sales` | sales by window and by product, the latest ones, the goal and the customers |
| `visitors` | sources, pages, countries, devices and the path to the payment |
| `ads` | ad spend next to the sales from ads |
| `sales_by_day` | real sales per day next to ad spend and what Meta claims |
| `sales_patterns` | week against week, each campaign, countries and ages, weekday and hour |
| `ad_health` | learning, fatigue, cost, delivery and audience shifts of the running ads |
| `payment_dropoff` | everyone who tapped buy and the step where each one stopped |
| `payment_trails` | everyone who opened the payment, one person at a time, with what Stripe recorded |
| `payment_rails` | card against PayPal, in-app browsers against normal ones |
| `ab_test` | which version sells more, with an honest verdict |
| `product_ladder` | whether the low price product leads to the big one |
| `email_leads` | what happened to everyone who left an email |
| `mail_campaign` | one list mail end to end (database source) |
| `buyer` | one buyer end to end |
| `support_inbox` | the mails customers sent you (database source) |
| `people` | everyone your business knows, one record per person: search, stage, tag, any segment filter, with the count of each stage |
| `person` | one person end to end: summary, timeline, your notes, tags and follow-up |
| `add_note` | a dated note on a person, with who wrote it (`by`) |
| `set_tags` | add or remove tags on a person, with who did it (`by`) |
| `set_stage` | set a person's stage by hand, or give it back to the app, with who did it (`by`) |
| `follow_up` | set, clear or mark done the follow-up of a person, with who did it (`by`) |
| `follow_ups` | the follow-ups overdue, due today and coming up |
| `segment` | run, save, list or remove a segment |
| `export_segment` | a segment as a CSV file in the exports folder |
| `forget_person` | delete everything the app's own database holds about one person (asks for a confirmation; with `CRM_DELETE=app_only`, only the app can) |
| `report_sale` | add a sale by hand |
| `send_test_alert` | a test alert to every phone with alerts on |
| `dashboard_layout` | read or set the groups, which cards show and their order |
| `number_card` | add, change or remove a card fed by a pushed number |
| `push_number` | push the current value of a named number |
| `post_to_feed` | post a line to the live feed, with an optional phone alert |
| `alert_rules` | list, add or remove alert rules |
| `app_page` | list, add, change or remove a custom page of the phone app |

`since` on the readings takes a local date (`2026-11-08`, midnight in your time zone) or an exact time (`2026-11-08T17:25:00Z`), so a change can be measured from its minute; it overrides `days`. Every reading leaves out robots and your own checks, and says "too few to decide" instead of naming a winner on too few sales.

## 12. Build your own dashboard, feed, alerts and pages

Ask your AI in plain words; these are the tools it uses.

**The dashboard.** `dashboard_layout()` shows the groups, their cards and every card there is. `dashboard_layout(groups=[...])` sets them: any group id and title, any order, any card in one group; a card left out is hidden. `dashboard_layout(reset=True)` goes back to the standard groups.

**Number cards and the number hook.** Any count, total or cost that lives elsewhere (newsletter subscribers, stock left, hosting cost, app users) becomes a card: `number_card(metric="subscribers", title="Newsletter subscribers", group="customers")`, fed by `push_number(metric="subscribers", value=184)` or from any script, cron job or automation:

```
curl -X POST https://YOUR-APP-ADDRESS/hook/number \
  -H "Content-Type: application/json" \
  -H "X-Control-DNA-Secret: THE-VALUE-OF-CONTROL_DNA_HOOK_SECRET" \
  -d '{"metric": "subscribers", "value": 184, "note": "optional"}'
```

Each value is kept with its time; the card shows the latest one, the change since the one before (green or red as you set `good`, up or down) and a history line.

**The live feed and the feed hook.** `post_to_feed(text="New stock arrived", kind="stock")` puts a line on the live feed next to the sales and visits; `alert=True` also sends it to every phone with alerts on. From anywhere:

```
curl -X POST https://YOUR-APP-ADDRESS/hook/feed \
  -H "Content-Type: application/json" \
  -H "X-Control-DNA-Secret: THE-VALUE-OF-CONTROL_DNA_HOOK_SECRET" \
  -d '{"text": "Deploy finished", "title": "optional", "kind": "deploy", "alert": false}'
```

Both hooks answer `401` without the right secret and `400` with a plain reason when the body is wrong.

**Alert rules.** `alert_rules(action="add", ...)` with one of: `sale_above` (`amount`), `no_sale_for` (`hours`), `spend_no_sale` (`amount`: ad spend today above it and no sale today), `metric_above` and `metric_below` (`metric`, `value`: a pushed number crossing the line), `follow_ups_due` (`value`: the hour of the day, default 9: one alert a day when follow-ups are due). Each rule fires once per event: each big sale once, once per quiet stretch, once a day for spend with no sale, once each time a number crosses its line. A fired rule sends a phone alert and puts a line on the live feed. `alert_rules()` lists them with how many times each fired; `alert_rules(action="remove", rule_id="...")` removes one. The running app checks them every minute.

**Pages of the phone app.** `app_page(action="set", name="Money", cards=["goal_month", "sales_vs_spend", "costs", "num:cost.hosting"], feed_kinds=["sale", "alert"])` adds a tab with those cards and the feed of those kinds. `feed_text` keeps only lines containing a word; `position` orders the tabs; `app_page(action="remove", name="Money")` removes it.

**The look.** `set_look(name="Linen Co", accent="#d9a441", sign_text="Linen Co. Est 2024", icon="bag", skin="terminal")`. `skin` is `terminal` or `pixel` (section 4); any other value is refused and nothing changes. A phone that already installed the app may keep the old icon until it is added to the home screen again.

## 13. The payment robot

`tools/pay_robot.py` makes a real test purchase on your store (a Stripe test card, or PayPal's sandbox) and checks the purchase was recorded where Control Room DNA reads it. Use it with test keys only.

```
python tools/pay_robot.py --base https://yourshop.com --slug linen-shirt --shots shots
python tools/pay_robot.py --rail paypal --base https://yourshop.com --slug linen-shirt
python tools/pay_robot.py --base https://yourshop.com --slug linen-shirt --check local --wait 360
```

It opens `--path` (default `/products/{slug}`) with `?test-run=1`, taps the button with `--buy-text` (default `Buy now`), fills the email step if one shows, pays, waits for the page after paying, then looks for the purchase: on the database source the row in your purchases table that names the Checkout session or carries the robot's email; on the local source a sale from the robot's email (`pay-robot@example.com` by default, always kept as a test so it never counts). The app reads Stripe every 5 minutes, so on the local source with Stripe use `--wait 360`. `--check none` skips the check; `--env-file` checks the purchases table with the `SUPABASE_URL` and `SUPABASE_KEY` of another keys file. `--device iphone` or `android` pays as a phone. For PayPal set `PAYPAL_BUYER_EMAIL` and `PAYPAL_BUYER_PASSWORD` to a sandbox buyer account; without them it tries to pay as a guest with a card, which PayPal often sends back to its login page. `--paypal-capture` is the path your store calls to capture a PayPal payment (default `/api/paypal/capture`). It prints one JSON line and exits with 0 when paid and recorded.

## 14. What is stored, and where

Everything is in `~/.control-dna/` (or `CONTROL_DNA_HOME`):

| File | What it holds |
|---|---|
| `control.db` | what each business reported and the money of each day this week, visit events (page path, random visitor and session ids, referrer without its query, country from the header, window size, device name, A/B tags, a salted hash of the IP), sales (amount, currency, product, order id, a masked email and its salted hash), leads (a masked email and its salted hash, the form name), pushed numbers, feed lines, alert rules, your CRM data (notes, tags, follow-ups, stages set by hand, saved segments, each person by the salted hash and the masked form of the address), settings (your PIN only as a salted hash) |
| `exports/` | the CSV files `export_segment` writes |
| `companies.json` | which AI company folder is which business (written by the AI Company System's ready businesses; the app also reads the one in `~/.one-brain/`) |
| `crm_site.json` | the emails left, payment steps and signed-in visits read so far for the People list, slice by slice (section 19), so the app and your AI never ask your database for the same slice twice |
| `.env` | the keys and the readings' settings you write there. Keep it private |
| `ads.json` | the last ad numbers read from Meta (or the demo's sample numbers, marked as such) |
| `live_state.json` | which alerts were already sent |
| `status.json` | when each reader last ran and its last error |
| `push_subs.json`, `vapid_private.pem`, `vapid_public.txt`, `push.log` | the devices that turned alerts on, the alert keys, and a line for each alert sent |

Full email addresses are kept only if you turn that on (`set_business(store_emails=True)`). What leaves this computer: the reads from Stripe, Meta, Resend and your own database with your own keys, the exchange rate read when the ad account is in another currency, and each alert's text through the push service of the phone (Google, Apple or Mozilla). To us goes only the licence check described in the Licence key section (the key, the product name and the machine id); none of your business data.

## 15. Coming from Measure DNA

Everything Measure DNA did is inside Control Room DNA, with the same names: the same readings, the same settings, the same tables. To move:

1. Install Control Room DNA as above. Your `~/.measure-dna/config.json` and any `MEASURE_` environment variables keep working as they are: Control Room DNA reads them after its own settings, and with `supabase_url` and `supabase_key` there it uses your database at once. `setup_status` shows each setting and where it came from.
2. Replace the `measure-dna` entry of your AI app with the `control-dna` entry of section 11.
3. When convenient, move the settings into Control Room DNA's own places (the keys file, or `set_data_source`), and delete the old file.

What changed: `who_is_here` also lists whoever tapped buy in the last 3 hours and marks your own visits instead of hiding them; a reading that cannot answer says what it needs instead of an error; the payment robot is `tools/pay_robot.py` with a check that follows the data source; and with the app running you also get the live store, the dashboard, the phone app and the alerts.

## 16. Keep it running

Run `python -m controldna run` as a service so it starts with the computer: on Windows with Task Scheduler (a task "At startup" that runs `python -m controldna run` in this folder), on Linux with a systemd unit whose `ExecStart` is the same command and `WorkingDirectory` this folder.

## 17. Tests

From inside the folder: `python -m unittest discover -s tests`. They run on a fresh home folder in a temporary place, never on your data, and never reach the internet.

## 18. Remove it

Stop the app, remove the script line from your site, remove the `control-dna` entry from your AI app, delete the Stripe restricted key in Stripe, then delete this folder and `~/.control-dna/` (it holds your CRM notes too: download what you want to keep first). Nothing else was changed on your machine.

## 19. People: the CRM

The People tab and ten tools keep one record per person your business knows, so you can see who each customer is, what they did, and what you said you would do for them.

**Who is a person.** Anyone the data knows by an email address, merged by that address: buyers (from the sales), people who left an email on a form, people who opened the payment on the browser where they left an email or bought before, visitors whose page view or payment step carries their address (database source, the `identity_raw_keys` of section 8), and, on the database source, people who wrote to your support inbox. A visit, a tap on buy or a payment step joins the person through the visitor id of their email or their purchase. Anyone you add a note, tag or follow-up to with a full address gets a record too, even before the data knows them. Your own addresses, test addresses and test orders never become people, by the same rule as the money (section 7). Purchases and emails left are read from the last 400 days, payment steps and signed-in visits from the last `crm_events_days` (90 by default; see What the People tab asks of your database, below).

**What each person shows.** First seen and last seen; where the first visit came from (the ad or the source, and the campaign when the link carried one); what they bought and the total paid, counting only money really charged; the timeline, newest first: the first visit, visits to the ad, shop and payment pages, taps on buy, the payment opened, the card form shown or not loaded, the payment closed, PayPal opened, left or paid, each purchase, each email left and, on the database source, the mails sent to them (your `mail_log` table), the mails they opened or clicked, and the messages they wrote (your table of received mails).

**Stages.** The app works out a stage from the data:

| Stage | When |
|---|---|
| Repeat buyer (`repeat`) | two orders or more (what one person pays within 30 minutes is one order) |
| Buyer (`buyer`) | one order |
| Opened the payment (`checkout`) | opened the payment, or went further, in the last `crm_events_days` (90 by default), and never bought |
| Lead (`lead`) | left an email and never opened the payment |
| Contact (`contact`) | only wrote to you, or was added by you |

You can set any of these by hand, or **Not interested** (`lost`), which only you set. Your stage wins until you give it back to the app (Auto in the app, `set_stage(who, "auto")` by chat); the person page always shows the stage the data says next to yours.

**Your own data on a person.** Dated notes, tags (like `vip`, `wholesale`, `asked about sizes`), one follow-up with a date and a line ("write to her on Friday about the bundle"), and the stage set by hand. It is kept in the app's own database (`control.db`) on either source; on the database source your tables are only read, never written.

**The People tab.** A search (address, tag, note, product or follow-up line), the stage chips with the count of each, and under Filters and segments: your saved segments, came from an ad, follow-up due, never bought, a tag, a product bought. Save as a segment keeps the filters on screen under a name; Download CSV downloads the people on screen. At the top, the follow-ups due today and overdue, and the switch for the daily alert. Tap a person for their page: the summary, the stage chips, the follow-up (Today, Tomorrow, Friday, In a week, or a date, with a line; Done keeps a dated note that it was done), notes, tags, the timeline, and the delete button. On a phone the pages stack; on a computer the timeline sits next to the rest. Both skins draw it.

**Full addresses.** Inside the app, behind your PIN, the People tab shows each address in full wherever the app has it: on the database source (your tables hold them), and on the local source once full addresses are on (`set_business(store_emails=True)`: new sales and leads keep them from then on; older ones stay masked). Otherwise it shows the masked form, like `ma***@shop.co`, and the tools still find the person by the full address you give, through its salted hash. The feed lines and the phone alerts keep masking addresses as before.

**Segments.** A segment is a set of rules, all of which must hold, that you can run, save and download. The rules:

| Rule | Keeps people who |
|---|---|
| `stage` | are in this stage (one, or a list) |
| `tag`, `not_tag` | have every tag given; have none of them |
| `bought`, `not_bought` | bought every product named (part of the name); bought none of them |
| `never_bought` | have no purchase |
| `from_ad` | first came from an ad (or, with false, did not) |
| `came_from` | first came from this source (search, instagram, email, direct...) |
| `spent_over`, `spent_under` | paid in total more or less than the amount |
| `older_than_days`, `newer_than_days` | were first seen more than, or within, that many days ago |
| `seen_within_days` | were last seen within that many days |
| `left_payment_within_days` | opened the payment within that many days and did not buy after it |
| `follow_up` | have a follow-up due (`due`), any follow-up (`any`), or none (`none`) |
| `search` | have the text in the address, a tag, a note, a product or the follow-up line |

For example: bought the shirt and never the bundle is `{"bought": "shirt", "not_bought": "bundle"}`; leads who never bought, older than 14 days is `{"stage": "lead", "older_than_days": 14}`; opened the payment and left in the last 7 days is `{"left_payment_within_days": 7}`. Ask your AI in plain words; it uses `segment(action="run" or "save", ...)`.

**CSV.** Download CSV in the app, or `export_segment(name)` by chat, which writes the file in `~/.control-dna/exports/` and answers with its path and count (not the addresses). Columns: email, stage, first seen, last seen, came from, campaign, orders, total paid, currency, products, tags, follow-up, follow-up line, notes, last note. A cell that a spreadsheet would run as a formula starts with a quote mark instead.

**Follow-ups.** The People tab lists the ones overdue, due today and coming up; the Follow-ups card in the Customers group of the dashboard counts them, and What needs you now says how many are due. One phone alert a day is there if you want it, off by default: turn it on in the People tab, or `alert_rules(action="add", kind="follow_ups_due", value=9)` for 9:00 in your time zone. It sends one line, like "3 follow-ups due today (1 overdue).", through the phone alerts of section 10, and nothing else. A follow-up is your reminder: the app never writes to anyone.

**Delete everything about a person.** The button at the bottom of a person page, or `forget_person(who)` by chat, which first says what would go and deletes only when called again with `confirm=true`. It deletes from the app's own database your notes, tags, follow-up and stage for that person and, on the local source, the emails they left and their visit events; their sales stay in your totals with no address and no visitor id on them. On the database source your store's own tables are not touched: the person still shows from them, with nothing of yours left on them. Alert texts already sent to a phone, and their line in `push.log`, are not changed.

**What the People tab asks of your database** (database source; on the local source everything is in the app's own file and read at once):

- **Purchases** (and the table of received mails, when you have one): read whole for the last 400 days, a thousand rows per request, kept for a minute. The list, the stages from buyer up, what each person paid and bought, and every segment rule that needs no visit (`stage` buyer and repeat, `tag`, `bought`, `not_bought`, `spent_over`, `spent_under`, `follow_up`, `search`) come from these alone.
- **The events table, narrowly**, and only these kinds: emails left (`type` `lead`, the last 400 days, in slices of 30 days), payment steps (`type` `funnel` whose step starts with `pay`, or that carries the person's address; the last `crm_events_days`, 90 by default, in slices of 7 days), and signed-in visits (`type` `pageview` that carries an address in an `identity_raw_keys` field; the same days, slices of 7 days). The slices sit on a fixed calendar (the 7 day ones are weeks, Monday to Monday in UTC). Each request asks for one slice or part of one, five columns (`occurred_at`, `type`, `recipient`, `subject`, `raw`), a thousand rows per page. With the index of section 8 on `(type, occurred_at)` each request is a short range of that index.
- **A little at a time, never twice.** One run lasts at most 25 seconds and the kinds take turns in it. Each slice read is kept in `crm_site.json` with the part of time it covers, until it falls out of the window. The next run first brings the newest slice up to now (a request of a few minutes or hours), then a slice that closed with a gap at its end, then goes on from the oldest slice not read yet. So a big store fills its window over a few runs and is never asked for the same slice twice; once full, a run costs one or two small requests per kind. In the app the runs follow each other by themselves, 10 seconds apart, until the window is full; the tab shows the buyers from the purchases at once and a bar with how far back each kind is read ("Payment steps: read back to Nov 07 of Aug 23"). Each call of a CRM tool does at most one run and says how far back the data goes.
- **While the window is filling** the tab and the tools say so, for example: "Payment steps are read back to Nov 07 so far, of the 90 days back to Aug 23: the app reads the rest by itself, a little at a time, while it runs."
- **When your database cancels a request** (a statement timeout), the newer half of that slice is asked once more; if that is cancelled too, that kind stops for this run and is not asked again for 10 minutes (Read again asks at once). Slices already read are kept. The list shows what it has and says what is missing and why, for example: "Payment steps were read back to Nov 07 only, not the full 90 days: your store's database cancelled the query (it ran past its time limit)." Nothing else stops working: notes, tags, follow-ups, stages, saved segments and the delete never read your database.
- **How often.** The newest slice is brought up to date when it is more than 10 minutes old, or at once with Read again; everything older is kept as it was read.
- **One person's page** reads only that person's events: by their visitor ids and their address, 14 days per request, over the last `crm_events_days` and the 30 days before they were first known, inside the same 25 seconds; on the database source also their mails in `mail_log`.

**A team on one CRM.** Each note, tag, stage set by hand and follow-up keeps who wrote it. The write tools take `by`, a short name like `Support` or `Mails` (up to 40 characters), so each worker, person or AI role, signs what it does; what is done in the app is signed `Owner`, or the word you set in the keys file as `OWNER_LABEL=Founder`. The person page shows the name next to each note, under the follow-up ("set by Mails") and on a stage set by hand ("Stage set by Sales"); a tag shows it when you hold the pointer on it. `person` and `people` return it, and the CSV has a `last_note_by` column. Rows written before 2.2.1 have no name and show none.

**Deleting is the owner's.** With `CRM_DELETE=app_only` in the keys file, the `forget_person` tool answers that deleting a person is done in the app by the owner, and deletes nothing; the button on the person page still works. The default, `owner`, lets both delete.

**Plans count in sales per campaign (2.2.3).** With `STRIPE_KEY` set, `sales_patterns` also reads paid subscription invoices from Stripe and counts each as an order at the amount actually paid, with the campaign its checkout carried. A campaign that sells plans no longer looks empty because the store table has no row for a plan. A payment the store already recorded is not counted twice.

**Coming from 2.1.0, 2.2.0, 2.2.1, 2.2.2, 2.2.3, 3.0.0, 3.0.1 or 3.1.0.** Nothing to do: the first start of 3.2.0 adds what is new to `control.db` (the CRM tables from 2.1.0, the names of who wrote each row from 2.2.0, the business reports from 3.0.0, the parts of a business, like the accounts of the Social System, from 3.1.0; the brands and the loop numbers of 3.2.0 need no new table) and keeps everything already there. Your store, your keys, your PIN, your phone app and your AI entry stay as they are; the app opens on the new Businesses tab, and the Live tab is one tap away.

## 20. Every business at once

The **Businesses** tab is the first screen. On top: **Money today** (the sum of every business's money of today), **Ad spend today** (every brand's ads), **Profit today** (money minus ad spend) and **Businesses running** (how many run, and how many AI employees are at work). Under it, **Your brands** (section 21): one row per brand that opens to its store, its ads and its profit. Under that, **Your offices**: one row per System you own (section 21), each with its status, its number, its newest line in full and, when it has one, its AI team at work. The Store row covers every store; each brand's own store opens from its brand row. Tap a row to open its office (`#b/<id>`): its main numbers as big tiles on top, the loop that System runs (section 21), then what it did and its details in sections that open with a tap. The AI Company office is where your AI team works: the employees at work and free, the teams, the questions that wait, and one row per team that opens its office.

Tap a business: its money today and this week as big tiles on top, its loop, its team's office big when it has an AI team (tap anyone for what they are doing now and what they finished last), the questions that wait for you, a form to give its team a task, and its feed (its own lines, who of the team does what, finished work) in a section that opens with a tap. The store's page also shows the store live: on the site now, taps on buy and visitors today, sales today and buyers, with one tap to the Live, People and Dashboard tabs. With nothing connected yet, every card says "Not connected yet" and what connects it: no zero is shown as if it were a reading. Nothing is cut short: long names and lines wrap, and a long caption shows its full text with one tap.

**Where each number comes from.**

- **The store**: this app's own sales (the tracker, Stripe, the sale hook) as soon as the store is connected here. A store that is not connected here (sold on another platform) reports like the other businesses.
- **Ad spend**: this app's own Meta reading (`META_TOKEN`, section 7); without it, the Ads System's report.
- **Every other business**: its report (below).
- **What counts as money of today**: a number that is fresh, in your currency (the unit is your currency in small letters, like `usd`) and labelled as today's (`Sales today`, `Paid today`, `Commissions today`). Any other number shows on its card without adding to the money. The engines never add to the money. A report older than 26 hours, or a number of today sent before midnight (your time zone), shows "No fresh data" and is not counted. When this app's own reading fails (Stripe or Meta did not answer), the last good number stays on screen marked as not fresh and is not counted until the next read works.
- **This week**: the days this app saw since Monday, added up.

**Reports.** A business, its Director (the AI employee that runs it) or any script tells the app how it is doing with one line, after each work block:

```
python -m controldna report ebook --status running --number 11.97 --unit usd --label "Sales today" --now "Book sold, 3.99 USD"
```

That runs from inside the `control-dna` folder. From any folder (the line to give a Director), call `server.py` by its full path with the same options:

```
python /full/path/to/control-dna/server.py report ebook --status running --number 11.97 --unit usd --label "Sales today" --now "Book sold, 3.99 USD"
```

The id is `store`, `ebook`, `music`, `freelance`, `affiliate`, `ads`, `social` or `ai-company`, or the id of another business you opened (below). `--status` is `running`, `idle`, `off` or `error`; `--now` is what it just did, in one line (the newest six are kept); `--number`, `--unit` and `--label` are its number; `--where` is where it works, like a site address. What a report leaves out keeps its last value. The tool `business_report` does the same for your AI.

**The Social System.** Each account of the Social System (one per Social Brain project) reports on its own, as a part of `social`. Social Brain does it after every run of its lanes once their environment has one more line, the full path of this app's `server.py` (the Social page shows this line with your real path filled in while no account is connected):

```
CONTROL_ROOM_SERVER=/full/path/to/control-dna/server.py
```

Each lane then runs `server.py report social --part <account> --detail-file <file.json> ...` by itself; nothing else to set. The Social row on the home adds up the followers of every account, with the change of the week, and takes the state of the account that is worst off (an error first, then a paused account, then running). Its page shows four big numbers on top: **Followers** (every account, with the gain of the week), **Followed back** (the share of the people followed who followed back in the latest week, with the average under it), **Today** (follows today out of the daily caps added up) and **Posts** (posted this week, and how many wait). Under them, the followers of the last 30 days as a line (hover or tap a day to read it) and the follows against the unfollows of the last 14 days as bars. Then one card per account: its state in plain words with the reason (why it is paused, or that it is coming back slowly after a pause), its followers and its week. Tap an account for its own numbers and charts, the pages it finds the people who follow back on, the work done this week and its latest news (last post, failed posts). Below, in sections that open with a tap: **Posting** (posted, waiting, failed and skipped; the next five posts in your local time with their networks, picture and caption; the last five; each failed post with its reason), **Content made with Motion DNA** (the posts in the calendar made with Motion DNA) and **What it did** (its lines). An account that has not reported for 26 hours is marked "No fresh data" and no longer sets the state; one quiet for 14 days drops off the page. Without a calendar or without pieces made with Motion DNA, the page says so in one plain line instead of showing a zero.

**Parts, for any business.** `--part <id>` (the same rules as a business id) makes a report one part's own: its status, line and number. `--detail-file <file.json>` adds that part's detail, a JSON object of at most 256 KB, read before anything is saved (the tool `business_report` takes `part` and `detail`). A business keeps its 20 newest parts. A business other than the Social System that has no report of its own shows the worst state of its parts and, when they all share one unit and label, their numbers added up. `business_detail` gives every part with its detail, and says each account of the Social System in a few words.

**The AI teams.** The app reads the teams of the AI Company System, never writes to them: the team status file `company_status.json` in `AI_COMPANY_OUT` (default `~/.ai-company/out/`), which the AI Company engine writes while its owner app (or its minute job) runs, and the map of which company folder is which business, `companies.json`, read from this app's home folder (`~/.control-dna/`) first, then from `~/.one-brain/` (or `ONE_BRAIN_HOME`), where the ready businesses command of the AI Company System 1.1.0 wrote it. A business with no team says so and shows the line that adds one (`ready_businesses.py --only <id>` in the engine folder). A team status older than 15 minutes shows who was at work then, marked as such.

**Questions.** Each business shows how many questions its team asked you. You answer them in the AI Company owner app (`AI_COMPANY_APP_URL`, default `http://127.0.0.1:8765`); the Answer button opens it. To answer from a phone, the owner app needs an address the phone reaches (its own guide says how): write that address as `AI_COMPANY_APP_URL`.

**A task for a team.** On a business's page (or the tool `team_task`): what to do, done when (the condition that closes it) and what it is for (who it is for and what it does for them, a short sentence). The app runs the AI Company engine's own command line (`cli.py task_add`, with your `AI_COMPANY_HOME`), which puts the task first on that company's board; its Director picks it up at its next work block. Nothing is sent, published or spent, and the engine's own licence check applies. The engine is found in `AI_COMPANY_ENGINE`, else in the folders its install guides use (`~/vibedna/ai-company-system/ai-company-system/engine`, `~/vibedna/ai-company-system/engine`, `~/.ai-company`); its own `.venv` Python runs it when there is one. When the engine is not found, the app says so in plain words and adds nothing.

| Setting (keys file or environment) | Default | What it is |
|---|---|---|
| `AI_COMPANY_HOME` | `~/ai-company` | your AI company folder, handed to the engine when a task is added |
| `AI_COMPANY_OUT` | `~/.ai-company/out` | the folder of the team status file |
| `AI_COMPANY_ENGINE` | the install folders above | the AI Company engine folder, the one with `cli.py` |
| `AI_COMPANY_APP_URL` | `http://127.0.0.1:8765` | the address of the AI Company owner app, opened by the Answer buttons |
| `ONE_BRAIN_HOME` (environment only) | `~/.one-brain` | where an older install kept the map and the reports |

**More businesses of a kind.** Every kit opens as many businesses as you want: a second store in another niche, a second label, a second ebook house. Each one is a business with its own id and one of the eight kinds, and gets its own row, office, team, money, status, feed and page (`#b/<id>`), right after the first business of its kind. The eight fixed ids above are always there and are each the first business of their own kind. Another id is small letters, digits and dashes (up to 40), like `candle-store`; use the folder name of its AI company, so its team is found without anything more.

To open one, its first report names its kind and its name, once:

```
python /full/path/to/control-dna/server.py report candle-store --kind store --name "Candle Store" --status running --now "Opened"
```

After that its Director reports with the id alone (`report candle-store --number 18 --unit usd --label "Sales today" ...`), and every tool takes the id: `business_detail("candle-store")`, `team_task("candle-store", ...)`, `business_report(id="candle-store", ...)` (the tool opens one with `kind` and `name` too). A report only ever changes its own card. An id the app does not know, sent without its kind, is refused and nothing is saved.

Opening one writes it in the map, `~/.control-dna/companies.json`. The map keeps one entry per business id; an entry is either its AI company folder (text, as the ready businesses command writes it) or an object with any of `folder`, `kind`, `name` and `app_sales`:

```json
{
 "store": "/home/you/ai-company/companies/store",
 "candle-store": {"folder": "/home/you/ai-company/companies/candle-store", "kind": "store", "name": "Candle Store"}
}
```

A fixed id is always its own kind. Another id takes its kind from the entry, or else from its folder's `company.json` (its `business` or `type`), with its name from there too; an entry whose kind cannot be told is left out. The team is the company whose folder name is the last part of `folder`, or the id when there is no folder. Entries other tools wrote stay as they are when the app changes the map.

The totals add every business: money of today, ad spend (every Ads engine, the app's own Meta reading first), profit, how many businesses run and the AI employees at work. The app's own sales (the tracker, Stripe and the sale hook) count on one store only, the first store, so two stores never count the same sale. When those sales belong to another store, say so once: `report candle-store --app-sales` (the tool: `app_sales=true`); `report store --app-sales` gives them back to the first store. The other store then reports its own sales like any business. The demo shows it with the Candle Store.

**Coming from One Brain.** The AI Company System 1.1.0 had its own screen for every business, One Brain. Control Room DNA 3.0 replaces it: one app, one PIN, one phone install. Change each Director's line from `python <one-brain folder>/onebrain.py report ...` to the `server.py report ...` line above (the options are the same). Until you do, this app also reads the reports the old line writes (`~/.one-brain/reports/`) and the old map, so nothing goes dark the day you switch. Then stop One Brain and delete its folder.

Everything here reads files on this computer; nothing new leaves it.

## 21. Brands, the Ads office and your Systems

**Brands.** A brand is one of your stores: the first store (`store`, named after your business) and every other store you open. Each brand row on the home shows, closed, its sales today, its ad spend today and its profit today; tap it for three columns:

- **Store**: sales today, sales this month and orders today. The store that counts this app's own sales adds up its sales of the month from the database; another store adds up the days this app saw its reports (it says so under the number).
- **Ads**: spend today and this month, the purchases and their value that Meta credits to the brand's ads within 7 days of a tap on the ad (over the last 7 days), and the profit of the ads (that value minus the spend). **See every ad** opens the Ads office at that brand.
- **Profit**: today and this month, sales minus ad spend. When the ad account counts in another currency than this app, the two are not taken from each other and the row says so.

Add a brand, or give one its ad account:

```
python -m controldna brand candle-store --name "Candle Store" --ad-account act_1234567890 --token-key META_TOKEN_CANDLES
python -m controldna brand store --ad-account act_9876543210
python -m controldna brand
```

The last line lists your brands and which ones have an ad account and a token. `--remove` takes a brand off (its reports and sales stay). The tool `set_brand` does the same for your AI, and `brands_overview` and `brand_ads` read them back.

**Connecting the ads of a brand.** The app reads your own Meta ad account with your own token, read only: it never changes, pauses or pays for an ad.

1. The token: in Meta Business Settings, Users, System users, add a system user, give it the ad account, and generate a token with the `ads_read` permission. Write it in the keys file: `META_TOKEN=...` for the first store. A brand whose account another token reads gets its own line, like `META_TOKEN_CANDLES=...`, named with `--token-key`. One token that sees several ad accounts serves every brand.
2. The ad account id: in Ads Manager, the number in the account menu (or `act=` in the address). The first store takes `META_AD_ACCOUNT` from the keys file, or `--ad-account`; every other brand takes `--ad-account`.

Within 10 minutes the app reads each account: one insights call at the ad level (one row per ad and day, from the first day of the month or 7 days back, whichever is earlier), one call for the status of the ads and one for the account's currency and time zone. Days are the account's own days. The answer is kept in `brand_ads.json` in the app's home and read again every 10 minutes. A brand without its token or account shows a plain "Connect this brand's ad account" step with the exact lines to add. A read that fails keeps the last good numbers, marked with their time and the reason. Once any brand's ads are read, **Ad spend today** on the home adds up every brand's ads.

**The Ads office.** Four tiles on top for every brand together (spend today, spend this month, sales from ads and their purchases over 7 days, ads profit over 7 days), then one card per brand with its own tiles and one row per ad: running ads first, then the ones that spent this month or in the last 7 days. Closed, a row shows the ad's name, its status (running, paused, in review, rejected, has issues), its spend, its sales from the ad and its profit over 7 days. Tap it for its campaign and ad set, its spend today, over 7 days and this month, its purchases and their value for the same three, its profit for the same three, its taps on the ad and views, and the spend per purchase. Sales from ads are Meta's count, not your store's: what your stores really sold is on the home.

**Your Systems.** The home shows one office per System you own. All eight show until you say which you have:

```
python -m controldna systems store,ads,social
```

(the tool `systems_owned` does the same). The ids are `store`, `ebook`, `music`, `freelance`, `affiliate`, `ads`, `social` and `ai-company`.

**The loop of each office.** Each business office shows the basic loop its System runs, step by step, with its own numbers:

| System | The loop |
|---|---|
| Store | visitors, tapped buy, orders, sales (read by this app for the store it counts; any other store reports them) |
| Ebook | books written, books published, copies sold, earned |
| Music | tracks made, tracks released, streams, earned |
| Freelance | jobs found, proposals sent, client replies, paid |
| Affiliate | articles live, visits, sales made, commissions |

A System fills its steps with its report, by the step names `visitors`, `tapped_buy`, `orders`, `sales`, `written`, `published`, `sold`, `earned`, `made`, `released`, `streams`, `found`, `sent`, `replies` and `visits`:

```
python -m controldna report ebook --step written=4 --step published=3 --step sold=3 --step earned=11.97
```

(the tool `business_report` takes `steps={"written": 4, ...}`). A step not reported yet shows a dash. The Ads, Social and AI Company offices have their own pages above instead of a loop.

## Credits

The people walking in the pixel store are the "RPG Urban" sprites by Kenney (kenney.nl), released under CC0 1.0 (public domain); the sprite sheet is included as `controldna/web/sprites.png`.

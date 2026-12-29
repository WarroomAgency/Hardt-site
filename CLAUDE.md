# HARDT — working notes for Claude

Static marketing site for **HARDT** (hardtrealestate.com), a d/b/a of
Fluid Developments LLC. (DBA officially filed as "HARDT",
per Michael 2026-08-04. Site copy uses HARDT throughout.) Client is Peter Eberhardt. Agency is War Room.
Read this before writing any code or copy in this repo.

Companion docs: `BUILD-NOTES.md` (placeholders + blockers).

---

## What this is

Peter buys houses as-is, as a principal, across four Northern California
counties. He does not broker, does not represent anyone, and does not assign
contracts. The site's job is to rank locally, earn a call from someone having a
bad year, and read as a person rather than a lead-gen funnel.

**Probate leads the brand** (Michael, Dec 2026). Peter relocated to Northern
California and the site was repositioned around inherited and probate property.
The homepage, hero, meta and share cards all lead with probate; the other three
service lines (as-is, foreclosure, rentals) stay live underneath for people who
arrive with a different situation, but nothing points at them first.

Stack is deliberately plain: hand-written HTML, one stylesheet, no framework, no
build step. Netlify serves the repo root. Do not add a bundler, a CSS framework,
or a JS dependency without a specific reason — the whole competitive advantage
here is being faster and cleaner than the template farms.

---

## Non-negotiables

These come from the locked brand book and from FTC/DRE exposure. Breaking one is
a bug, not a style preference.

### Content integrity

- **Never publish a number that isn't verified.** Peter's intake contained
  conflicting figures (see `BUILD-NOTES.md`). Until they're reconciled, the only
  claims allowed are: *Since 2021*, *Four counties*, *~14 days*, *No assignments*.
- **No testimonials or reviews** until they exist on a platform where they can be
  verified, with attribution. FTC endorsement rules apply.
- **Stock photography: free stock only (Pexels/Unsplash), hand-picked, licence
  checked.** Michael's ruling, 2026-08-04, superseding the older blanket ban.
  Generic slots (hero, county streets) may use free stock; anything implying
  it's Peter's work — portrait, before/after, project-1..4 — stays illustrated
  until his real photos land. Sources logged in `photos-in/SOURCES.md`. The
  cliché bans in `PHOTO-BRIEF.md` still apply in full.
- **Never publish a property address.** No street addresses anywhere on
  the site (Michael, Aug 2026): not on project cards, not in story
  headings, not in image alt text. Work is shown by what was done
  (kitchen, exterior, bathroom), and stories are told by situation. City
  and county are fine; street and number are not.
- **Show the work, never count the projects.** The showcase demonstrates
  the standard we hold. It must never read as an inventory ("five recent
  projects") — that frames a young company as small rather than careful.
- **The proof point is a policy, never a statistic.** Write it exactly:
  *"We don't assign contracts. If it doesn't close, we buy it ourselves."*
  Never convert it to a percentage. (Was "I buy it myself" — changed to team
  voice per Michael, 2026-08-04.)

### Legal

Every page carries the principal-buyer line in the footer. Peter holds **no DRE
licence**, so this states the exemption he operates under (kept with the plain
"HARDT" DBA — he is still buying real estate without a licence):

> HARDT buys property as a principal for its own account. We are not
> a licensed real estate brokerage, we do not represent buyers or sellers, and we
> do not provide legal, tax or financial advice.

The `/stop-foreclosure/` pages are compliance-sensitive — California Civil Code
§§1695 and 2945 govern equity purchases and foreclosure consulting. Those pages
educate and state options. They never offer foreclosure consulting services.
Blair at API Law reviews them before they go live.

### Voice

Direct, warm, never salesy. Plain sentences, honest numbers, no jargon, no
pressure. Bad news arrives at the same volume as the good — when listing is the
better move for a seller, the site says so.

Never: exclamation marks, all-caps urgency, countdown timers, "act now",
"limited time", fake scarcity. The brand book's *don't sound like this* example
is literally a competitor's meta description.

Always **HARDT** in all caps. Never Hardt or hardt.

**Team voice, not solo-operator voice** (Michael, 2026-08-04). Operational copy
says "we / us / our team", never "I come look at it myself". Three exceptions
keep first-person singular: the founder story (About + the homepage founder
blurb — it's Peter's own narrative), FAQ questions written in the homeowner's
voice ("Do I pay transfer tax?"), and the visitor-facing CTA "Get my offer".

---

## Design system

Everything lives in `assets/site.css`. Use the tokens; don't hardcode colour.

| Token | Value | Use |
|---|---|---|
| `--charcoal` | `#1A1A1A` | Dark bands, headings |
| `--cream` | `#F0EBE4` | Page background — leads |
| `--bronze` | `#8B7355` | **Logo hairline and focus rings only.** Never recoloured. |
| `--bronze-ink` | `#7D674C` | Small bronze text on cream — 4.52:1 |
| `--bronze-light` | `#9B815F` | Small bronze text on charcoal — 4.72:1 |
| `--gray` | `#666666` | Secondary copy |

The two bronze tints exist because `#8B7355` on cream is 3.78:1 and fails AA for
small text. **Do not "simplify" them back to one bronze** — that reintroduces the
failure. The logo hairline stays exactly `#8B7355`.

**The 85/15 rule.** Cream leads, charcoal frames the one moment that matters. If
a page is more than about a third dark, it's drifting. The homepage runs 30%
after Peter asked for more colour balance — that's near the ceiling, so new dark
bands should replace existing ones rather than add to them.

**The serif rule.** `Source Serif 4 Italic` marks exactly **one** line per page —
the warmest sentence on the surface. Never headlines, never body copy, never
bold, never caps. Sentence case only.

**Type rhythm:** eyebrow (RHD 800, caps, bronze) → headline (RHD 900) → body
(DM Sans) → the one serif line. That order is the brand's fingerprint.

Fonts are self-hosted in `assets/fonts/` — three variable WOFF2 files, 87KB.
**Do not add a Google Fonts link**; it undoes the performance work and adds a
third party to the critical path.

---

## Page conventions

Every page needs, without exception:

- Exactly one `<h1>`, no skipped heading levels
- Self-referencing canonical, unique title (50–60 chars) and meta description
  (140–158), unique OG image
- JSON-LD appropriate to the page type. Sitewide: `Organization`, `WebSite`.
  Per page: `LocalBusiness` on county/contact, `Service` on service and matrix
  pages, `FAQPage` only where the Q&A is visibly on the page, `Person` on About.
  **Never mark up something the page doesn't show.**
- The shared header and footer, copied verbatim from `index.html`
- Added to `sitemap.xml` **when it ships, not before** — a sitemap full of 404s
  wastes crawl budget

### County × service matrix pages

The ranking engine, and the easiest thing to get wrong. Sixteen pages at
`/{county}/{service}/`.

**The 40% rule:** at least 40% of each page must be unique to that county and
service — not find-and-replaced. The test: *if you could swap the county name and
the page would still be accurate, it isn't finished.* That single test is what
separates this from the doorway-page farms Google filters.

Unique material per county: recorder's office and recording turnaround, Superior
Court probate division and typical wait, documentary transfer tax including city
add-ons, trustee-sale timeline, permit department reality for unpermitted
additions, dominant housing stock and era, local deal-killers (Natomas Basin flood
designation and parcel-by-parcel flood determinations in Sacramento, Delta levee
designation, peat subsidence and well/septic certification in San Joaquin,
ag-adjacent parcels and SGMA groundwater in Kern, critically overdrafted
subbasins and the city rental register in Fresno).

Every market figure gets a source and a date, and is refreshed quarterly.

Target 1,100–1,600 words. Padding reads as padding to Google and to homeowners.

---

## Verify before committing

Run these. They have each caught a real bug already.

```bash
python3 -m http.server 8100 &
# then, per page: render at 1440 and 390 and check
```

- Single `<h1>`, clean heading order
- Zero horizontal overflow at 390px
- **Contrast: walk every text node against its computed background.** This caught
  form labels inheriting cream onto a white card (invisible), and a bronze tint
  sitting exactly on the 4.5 threshold.
- No tap target under 24px (WCAG 2.2 AA)
- JSON-LD parses; types are what you intended
- No console errors
- `grep -rn "000-0000"` — the placeholder phone must not reach production

---

## Facts about the business

Do not invent these. They come from Peter's intake.

**Counties and cities.** Sacramento (Sacramento, Elk Grove, Citrus Heights,
Rancho Cordova, Folsom, Galt, Carmichael, Fair Oaks, Orangevale) · San Joaquin
(Stockton, Lodi, Tracy, Manteca, Lathrop, Ripon, Escalon) · Fresno (Fresno,
Clovis, Sanger, Reedley, Selma, Kingsburg, Fowler, Kerman, Coalinga) · Kern
(Bakersfield, Shafter, Wasco, Tehachapi, Ridgecrest).

The three Southern California counties retired in December 2026 (San Diego,
Riverside, San Bernardino) still have 301s in `_redirects`, generated from a
`retired` list in `tools/pages.py`. Do not delete those: the URLs were
indexed.

**Won't buy:** under $100k · under ~50% equity · subject-to with no equity ·
vacant land · commercial · timeshares · anything where title can't be cleared.

**Will buy:** up to ~$1.2M, single and multi-family, major work including fire
and water damage, inherited and probate, pre-foreclosure and NOD, liens and title
problems, tenant-occupied, houses full of contents.

**Operations.** Do not publish where Peter is based, or name any city as his
location — the site speaks in counties only. A city may appear as somewhere he
*buys in*, never as a base. Subcontracts all renovation. ~14 days to close.
Responds within 15 minutes, 8am–6pm. Handles ~50 web leads/month. Every lead goes
to Peter directly — no call centre, no assistant screening.

**Kern has no map presence.** Google caps a service area at roughly a two-hour
drive from where he actually operates, and Bakersfield is well beyond that.
Kern is covered by the website only, and it is now the *southern* end of the
territory rather than the northern one.
Do not write copy implying a Bakersfield office.

---

## Deploy

Netlify, repo root, no build command. `netlify.toml` sets headers, HSTS, cache
policy and noindex on `/thank-you/`. Push to `main` redeploys.

The lead form posts to Netlify Forms as `hardt-lead` with a honeypot on
`company`. Form notifications must be enabled in the Netlify UI — they're off by
default and submissions pile up silently.

---

## How pages are generated

**Do not hand-edit the HTML.** Every page is generated:

```bash
python3 tools/pages.py      # content -> 18 pages
python3 tools/make_images.py # placeholder art (delete once real photos land)
```

`tools/build.py` holds the shell — head, header, footer, breadcrumbs, schema
graph. `tools/pages.py` holds the content. Editing `index.html` directly means
your change is gone on the next run, and the shared chrome silently drifts.

Interaction lives in `assets/site.js` — reveals, mobile drawer, before/after
slider, accordions, sticky call bar. Vanilla, no dependencies. Everything must
keep working with JS disabled.

## State

Built: 39 pages — the original 18, plus the twelve county×service matrix
pages, a Resources hub with four explainers, and the honest-math calculator
(`/resources/cash-offer-vs-listing/`, progressive enhancement in `site.js`).
The county research layer lives in `tools/research.py` — every figure has a
source URL and a check date (**refresh quarterly**; a refresh is an edit
there plus a re-run, not a copy hunt). Matrix copy lives in
`tools/matrix.py`; each page is 1,100+ words and ≥50% unique vs its
siblings, measured as 8-word phrase overlap (the 40% rule, with margin).
Measure phrasing, not vocabulary: a shared-word-set metric says every page
fails and is wrong. `sitemap.xml` is now
generated by `tools/pages.py` from the page list — never hand-edit it.

Photography: hero and the Kern county slot carry hand-picked Pexels photos;
Sacramento carries a public-domain Wikimedia photo of an actual Sacramento
cul-de-sac (sources and licences in `photos-in/SOURCES.md`). **San Joaquin and
Fresno have no county photo** and fall back to the generated SVG. Do not reuse
a Southern California street for them, and do not substitute a Midwest one
either — both were searched for in December 2026 and the honest conclusion was
that free stock has nothing credible for those two counties. Portrait,
before/after and project slots remain illustrations pending Peter's photos.

The county SVG fallback carries **no** "Illustration" badge: `pic()` only emits
one when a `tag=` argument is passed, which the county cards do not do. That is
fine — the art is plainly vector and nobody reads it as a photograph.

**The hero photo is still Southern California** (dry SoCal hills, chosen in
August 2026). It is the most prominent image on the site and is now
geographically wrong for the brand. Replacing it outranks either empty county
slot.
Favicons and the og-home social card are real (og-home.jpg is generated in
brand type from the package fonts).

Blocking (all on Peter — see CLIENT-ACTIONS.md for the chase email):
reconciled numbers, hours conflict, DBA filing + Blair's legal read, his
project photos. All five project photos are Southern California work
(Bakersfield and Lancaster); a Northern California repositioning has no local
photography behind it yet. Ops: Netlify form notifications + the
RESimpli hop are documented in CLIENT-ACTIONS.md and not yet set up.

**`/hello/` — job-site sign QR landing** (Oct 2026). Content in
`tools/hello.py`. Noindexed, out of the sitemap, stripped-down chrome
(`chrome_top`/`chrome_bottom` overrides in `build.render`). Shows the
*sign* number (661) 493-9127, not the canonical NAP — that's deliberate,
it matches the printed sign. Own Netlify form `property-inquiry` →
`/hello/thanks/`; enable its notifications in the Netlify UI. GA4 event
`hello_choice` records which option a scanner picks.


---

## December 2026 — the Northern California / probate pivot

Peter relocated north. In one pass: San Diego, Riverside and San Bernardino were
retired; Sacramento and San Joaquin were added; Kern stayed. The phone moved to
the Sacramento number **(279) 205-3490**. The brand was repositioned around
probate.

Research for the two new counties was read from primary sources and is in
`tools/research.py` (checked December 2026). The facts that earn those pages:

- **Sacramento probate is not downtown.** It is heard at the William R. Ridgeway
  Family Relations Courthouse; records and kiosks are Room 214, photo ID
  required. The court publishes *probate notes* listing a petition's defects
  before the hearing, and trust/estate filings from Feb 2007 are on the portal.
- **Sacramento transfer tax has a city/county split.** $1.10 per $1,000
  countywide, plus $2.75 per $1,000 inside city limits (City Code §3.16.020),
  collected at recording. $3.85 vs $1.10 across a line on a map.
- **Natomas Basin carries an A99 flood designation** (since June 2015). Owners
  with a federally-backed mortgage still need flood insurance because the levee
  work is unfinished, and it is set parcel by parcel.
- **San Joaquin's probate court says it is backlogged.** Its own page asks that
  filings with a court date inside 30 days be brought in person rather than
  e-filed, and asks people not to call to chase pending e-filings.
- **San Joaquin transfer tax**: $0.55 per $500 county (R&T 11911), plus
  Stockton's $0.275 per $500 (Muni Code §3.20.020, voter-adopted 1998). An old
  $3.00-per-$1,000 figure still circulates; that was a superseded charter
  ordinance. Do not publish it.
- **Stockton deeds are fussy.** The transfer tax declaration must be inside the
  body of the deed, signed by the grantor, naming the city or "unincorporated",
  and an exemption needs its R&T code on the face plus an affidavit at the
  counter.

Still Southern California and needing a decision:

- `/hello/` shows the printed sign number **(661) 493-9127**, a Bakersfield
  area code, because it matches physical job-site signs. If those signs are gone
  or being reprinted, change it in `tools/hello.py`.
- `HANDOFF.md`, `COMPETITOR-NOTES.md` and `PHOTO-BRIEF.md` still describe the
  original Southern California brief and competitor set. They are historical
  records of that engagement, not current instructions.


---

## SEO / AEO / GEO layer (Dec 2026)

Added in the same pass as the probate pivot. The principle: the thing that
earns rankings, featured snippets and citations in generative engines is the
same thing, namely verifiable specifics with a source attached. There is no
separate trick for any of the three.

### Components in `tools/build.py`

- `answer(text)` — a short, self-contained answer sitting immediately under a
  question heading. Keep to roughly 40-60 words and make it true without the
  surrounding page, because it is the block most likely to be lifted whole.
- `keyfacts(rows, title)` — definition list of the hard numbers with the
  statute beside each.
- `table(caption, headers, rows)` — fact table. Tables are the single most
  liftable block on a page; put the numbers in one rather than in prose.
- `related(items, title)` — internal links. Use them.

Page dicts now also accept: `article` (adds Article schema), `cites` (list of
`(name, url)`, rendered as `citation`), `howto` (`(name, [(step, text)])`),
and `updated` (feeds `dateModified` and sitemap `lastmod`). Every page gets
`speakable` pointing at `h1` and `.answer`.

### `llms.txt`

Generated by `write_llms()` in `tools/pages.py` from the page list, so it
cannot drift. Deliberately states the things a model should NOT infer, in
particular that no testimonials exist anywhere on this site. Regenerate by
running `tools/pages.py` like everything else; never hand-edit it.

### The probate cluster

`tools/probate.py` holds six explainers at 835-990 words each, built on the
California Probate Code rather than on the summaries of it. The figures were
read from leginfo in December 2026 and each carries its section number,
because the circulating versions are wrong in specific, checkable ways:

| Fact | Section | Note |
|---|---|---|
| Small-estate affidavit | §13100 | Statute prints $166,250; in force is $208,850 for deaths from 1 Apr 2025 |
| Primary residence petition | §13151 | Up to $750,000. **Not** the affidavit limit, despite what most pages say |
| How the limits move | §890 | Judicial Council, every 3 years, CPI, rounded to $25; next 1 Apr 2028 |
| Which limit applies | §890(d) | The one in force at the **date of death**, not the filing date |
| Court-confirmed sale floor | §10503 | At least 90% of the probate referee's appraisal |
| First overbid | §10311 | 10% of the first $10,000 plus 5% of the balance |
| Notice of Proposed Action | §10586 | Not less than 15 days |
| Inventory and appraisal | §8800 | Within 4 months of letters issuing |

**Do not update any of these from a blog post.** Open the section on leginfo.
The dollar thresholds are the ones most likely to go stale: re-check them at
each quarterly refresh, and in full on 1 April 2028.

### Entity consolidation

`SAME_AS` in `tools/build.py` feeds `sameAs` on both Organization and
LocalBusiness. It holds the Google Business Profile (by Maps CID) and
@hardtrealestate, both verified against the live panel in December 2026.
**Only add a URL you have actually opened.** A wrong `sameAs` makes
disambiguation worse, and this brand already shares the SERP with unrelated
Hardt brokerages in Texas and Nebraska.

The Business Profile is the other half of this and is **not** in the repo. Its
description still named San Bernardino as of 20 Dec 2026 — see
`BUILD-NOTES.md`. Site and profile must agree or neither ranks cleanly.

### Internal linking

A page nobody links to is a page nobody finds, and this site had several.
`/areas/` and `/resources/` had zero body links, the county hubs had one each,
and `/resources/probate-timeline/` had one on a site whose brand is probate.
If you add a page, link to it from somewhere in `<main>`, not only from the
footer chrome.

### Measuring

`grep` is not a quality check. Measure matrix uniqueness as 8-word phrase
overlap (see the State section), and remember that the short titles and
descriptions on `privacy`, `terms`, `accessibility` and `thank-you` are
pre-existing and deliberate-by-neglect rather than regressions.


---

## December 2026 — Fresno County added

Fresno is the fourth county and sits in the middle of the territory, between
San Joaquin and Kern. Research read at primary sources in December 2026 and
stored in `tools/research.py`. The facts that carry those pages:

- **Probate is at the B.F. Sisk Courthouse**, 1130 O Street, third floor. The
  probate clerk's counter closes at **3pm Monday to Thursday and noon on
  Friday**, while the courthouse itself stays open to five. A **Probate
  Examiner** reviews every petition before the hearing and publishes notes
  listing its defects; the court is explicit that **emails and faxes do not
  cure a deficiency** — it takes a declaration, amendment or supplement. Since
  1 July 2025, represented parties who have appeared must accept electronic
  service (CCP §1010.6).
- **Transfer tax is genuinely flat.** $0.55 per $500 (R&T §11911) and the
  county states that this is the *only* transfer tax imposed, with any city tax
  **contained within** that rate rather than added to it. No monument fees.
  So $1.10 per $1,000 everywhere in the county, against $3.85 inside the City
  of Sacramento. Do not add a city line for Fresno; there isn't one.
- **The recorder's index stops at 1 January 1981.** Documents from that date
  are searchable by grantor, grantee, date, number and type. Everything older
  — back to 1856 — is scanned images of the original books with **no search**.
  This is the single most useful Fresno fact for an estate, because estates are
  exactly who needs a 1971 deed.
- **Groundwater is the rural deal-killer.** The Kings subbasin is high priority
  and critically overdrafted (GSP approved by DWR August 2023) and the
  Delta-Mendota subbasin on the west side runs roughly 140,000 acre-feet of
  annual deficit. **Do not publish a well-permit prohibition**: AB 429 and
  AB 1563 were proposals and did not become law. The honest claim is overdraft
  plus the risk to a domestic well, not a permit rule.
- **The city rental register is the urban one.** Fresno's Rental Housing
  Improvement Act requires rental property to be registered; registration is
  free, non-responders are listed as noncompliant and fined, and the registry
  is publicly searchable. The requirement that catches people is the **local
  contact** with full authority to act, so city notices can be personally
  served — which an out-of-state heir does not have. Units under ten years old,
  or inspected by another agency, may apply for exemption after registering.
  Regulations updated effective 1 March 2025.

**Fresno has no map presence**, for the same reason Kern does not: it is beyond
the drive radius Google will accept for a service area. Website only. Do not
write copy implying a Fresno office.

### What a fourth county did to the uniqueness numbers

Adding a county makes the "unique vs. every sibling" metric stricter
mechanically, because each page is now measured against fifteen others rather
than eleven. The lowest figure moved from 50.7% to **42.4%**. All sixteen pages
still clear the 40% rule, but the margin is thinner and **a fifth county would
need new shared-template work, not just new copy**.

Measure both of these, because they answer different questions:

- **Unique vs. all siblings** — currently 42.4% at worst. Gets harsher as pages
  are added. Useful as a trend, misleading as an absolute.
- **Worst same-service pair across counties** — currently **82.3% unique**.
  This is the real doorway-page test, since it compares the two pages most
  likely to look like find-and-replace of each other. It is the number to
  defend.

High overlap *within* one county across different services is expected and
fine: those pages legitimately share that county's fact blocks.

### Answer blocks on matrix pages

All sixteen matrix pages now carry a bespoke `answer()` block under the intro —
40 to 60 words, true without the rest of the page, written to be lifted whole
by a featured snippet or a generative engine. They are in `ANS`-style `ans=`
keys inside `tools/matrix.py`. **Write a new one by hand for any new page.** A
templated answer block is worse than none: it is the most-quoted text on the
page and boilerplate there reads as boilerplate everywhere.

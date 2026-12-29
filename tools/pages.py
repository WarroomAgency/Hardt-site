#!/usr/bin/env python3
"""Content for every page. Run: python3 tools/pages.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build import (write, cta, faq_block, pic, og_img, SERVICES, COUNTIES,
                   PHONE_DISPLAY, PHONE_HREF, EMAIL, PHONE_ICON, SITE,
                   answer, keyfacts, table, related)
from research import RESEARCH, TENANT, FORECLOSURE_STATE, CHECKED, sources_line
from matrix import M, FAQ_EXTRA, NARR_EXTRA
import hello  # /hello/ — job-site sign QR landing page
import probate  # /resources/ — the probate explainer cluster

P = []


def _srcset(slot, ext):
    """1x always; 2x only when the file actually exists. A srcset that
    promises a 2x that isn't there breaks the image entirely on retina
    displays — the browser requests the 404 and renders nothing."""
    import os
    one = f"/assets/img/{slot}.{ext}"
    two = f"/assets/img/{slot}@2x.{ext}"
    return f"{one} 1x, {two} 2x" if os.path.exists(two.lstrip("/")) else one


# Work showcase. Captions describe the work, never the property: no
# addresses anywhere on the site (Michael, Aug 2026), and no framing that
# counts projects — this shows the standard, not an inventory.
SHOWCASE_ITEMS = [
    ("project-1", "Kitchen", "Cabinets, counters, appliances and floor, replaced as one job."),
    ("project-2", "Exterior", "Paint, roofline and frontage brought back from bare and tired."),
    ("project-3", "Bathroom", "Taken back to the studs and rebuilt, tile and fixtures included."),
    ("project-4", "Living space", "Floors, walls and light throughout the main rooms."),
    ("project-5", "Grounds", "Driveway, yard and the parts most buyers walk away from."),
    ("project-6", "Kitchen detail", "The finish level we hold, whatever the house cost us."),
]


def showcase(limit=6):
    """The work strip. Every tile carries a real photograph; a slot with
    no photo yet is skipped rather than shown as a placeholder, so the
    grid never looks half-built."""
    import os
    out = []
    for i, (slot, label, note) in enumerate(SHOWCASE_ITEMS[:limit]):
        if not os.path.exists(f"assets/img/{slot}.webp"):
            continue
        out.append(
            f'<figure class="shot-card" data-reveal data-reveal-delay="{(i%3)*70}">'
            f'{pic(slot, f"{label.lower()} in a house renovated by HARDT", "media media--4x3", w=1000, h=750)}'
            f'<figcaption><span class="shot-card__k">{label}</span>'
            f'<span class="shot-card__v">{note}</span></figcaption></figure>')
    return "".join(out)


def team_shot(slot, name):
    """Square team headshot: real photo once processed, honest
    placeholder otherwise — never stock, never an avatar library."""
    import os
    if os.path.exists(f"assets/img/{slot}.webp"):
        return pic(slot, f"{name}, HARDT", "media", w=800, h=800)
    return ('<div class="shot"><div class="shot__ph">'
            f'<span>Photo of {name} to come</span></div></div>')


def hero_img():
    """Hero art is positioned by .hero__bg itself, so no .media wrapper."""
    import os
    if os.path.exists("assets/img/hero.webp"):
        return (f'<picture><source type="image/webp" srcset="{_srcset("hero", "webp")}">'
                f'<img src="/assets/img/hero.jpg" srcset="{_srcset("hero", "jpg")}" '
                'alt="" width="1800" height="1150" fetchpriority="high"></picture>')
    return '<img src="/assets/img/hero.svg" alt="" width="1800" height="1150" fetchpriority="high">'


def ba_img(slot, alt):
    """The comparison slider needs bare <img> with its own class, no wrapper."""
    import os
    cls = "ba__" + slot
    if os.path.exists(f"assets/img/{slot}.webp"):
        return (f'<img class="{cls}" src="/assets/img/{slot}.jpg" '
                f'srcset="{_srcset(slot, "jpg")}" '
                f'alt="{alt}" width="1200" height="800">')
    return f'<img class="{cls}" src="/assets/img/{slot}.svg" alt="{alt}" width="1200" height="800">'


TEL = f'<a class="tel" href="{PHONE_HREF}">{PHONE_ICON}{PHONE_DISPLAY}</a>'

# ══════════════════════════════════════════════ HOME
# ── Homepage sections Peter asked to hide, Aug 2026 ─────────────────────
# Kept rather than deleted: he wants to see the leaner order first, and
# both are likely to come back somewhere. Flip to True to restore them
# exactly where they were, between the founder band and the closing CTA.
SHOW_HOME_EXTRA = False
_HOME_EXTRA = """<section class="band paper">
  <div class="shell">
    <p class="eyebrow" data-reveal>The work</p>
    <h2 class="h-sect" data-reveal>What a finished HARDT house looks like.</h2>
    <p class="lede" data-reveal>We don&rsquo;t flip contracts, so every house we buy is one we have to finish ourselves. This is the standard, and it&rsquo;s the same whether the house came to us spotless or full.</p>
    <div class="showcase" style="margin-top:44px">{showcase()}</div>
    <div class="btnrow" data-reveal><a class="btn btn--ghost" href="/how-weve-helped/">How we&rsquo;ve helped homeowners</a></div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>Where we buy</p>
    <h2 class="h-sect" data-reveal>Four counties, and we drive to all of them.</h2>
    <p class="lede" data-reveal>Boots on the ground from the capital region down the valley, and we do the walkthrough in person in every one of them.</p>
    <div class="grid grid--4" style="margin-top:42px">
      {"".join(f'''<a class="county" href="/{s}/" data-reveal data-reveal-delay="{i*70}" style="padding:0;overflow:hidden">
        {pic(f"county-{img}", f"A residential street in {n}", "media media--4x3", w=1000, h=750)}
        <div style="padding:22px 24px 26px"><p class="county__name">{n}</p><p class="county__cities">{c}</p>
        <span class="card__link" style="margin-top:14px;display:inline-block">Selling here</span></div></a>''' for i,(s,n,img,c) in enumerate(COUNTIES))}
    </div>
  </div>
</section>

"""
HOME_EXTRA = _HOME_EXTRA if SHOW_HOME_EXTRA else ""

P.append(dict(
    url="/", title="Sell an Inherited House in Northern California | HARDT",
    desc="We buy inherited and probate houses across Sacramento, San Joaquin, Fresno and Kern counties. As-is, contents included, on the court's timeline not ours.",
    body=f"""
<section class="hero hero--art hero--banner" data-hero>
  <div class="hero__bg">{hero_img()}</div>
  <div class="shell">
    <p class="eyebrow">Sacramento &middot; San&nbsp;Joaquin &middot; Fresno &middot; Kern</p>
    <h1 class="h-hero">Sell an inherited house, anywhere in Northern California.</h1>
    <p class="hero__promise">Probate takes as long as it takes. One walkthrough, one honest number, and we work to the court&rsquo;s calendar rather than against it.</p>
    <div class="btnrow"><a class="btn btn--ghost" href="#offer">Skip ahead and get my offer</a></div>
  </div>
</section>

<section class="band paper">
  <div class="shell">
    <p class="eyebrow" data-reveal>What we handle</p>
    <h2 class="h-sect" data-reveal>When a house becomes a problem, everyone shows up with an offer. Nobody shows up with a conversation.</h2>
    <p class="lede" data-reveal>Inherited property is most of what we do. These are the others, and if yours isn&rsquo;t here, call anyway. It probably still has a way forward. Our <a href="/resources/">plain-English guides</a> cover the probate side in detail, and <a href="/areas/">where we buy</a> lists every city.</p>
    <div class="grid grid--4" style="margin-top:46px">
      <a class="card" href="/inherited-house/" data-reveal><h3 class="h-card">You inherited it</h3><p>Probate, siblings, and a house that can come with everything still in it. We&rsquo;ll carry the heavy part.</p><span class="card__link">Inherited &amp; probate</span></a>
      <a class="card" href="/sell-my-house-fast/" data-reveal data-reveal-delay="80"><h3 class="h-card">The house needs work</h3><p>Deferred maintenance, a failed inspection, damage you&rsquo;d rather not pay to fix. As&#8209;is means as&#8209;is.</p><span class="card__link">Selling as-is</span></a>
      <a class="card" href="/stop-foreclosure/" data-reveal data-reveal-delay="160"><h3 class="h-card">You&rsquo;re behind on payments</h3><p>A Notice of Default isn&rsquo;t the end of the road. There are more options than most people are told.</p><span class="card__link">Foreclosure &amp; liens</span></a>
      <a class="card" href="/sell-rental-property/" data-reveal data-reveal-delay="240"><h3 class="h-card">You&rsquo;re done being a landlord</h3><p>Tenants in place is fine. Truly. Occupied, mid&#8209;lease, deferred maintenance and all.</p><span class="card__link">Selling a rental</span></a>
    </div>
    <div class="btnrow" data-reveal><a class="btn btn--ghost" href="/situations/">All ten situations we handle</a></div>
  </div>
</section>

<section class="band">
  <div class="shell split">
    <div>
      <p class="eyebrow" data-reveal>The work</p>
      <h2 class="h-sect" data-reveal>We buy the house, then we actually fix it.</h2>
      <p data-reveal style="margin-top:22px">Every house we take on gets renovated and put back into use. That&rsquo;s the business, not paperwork, not flipping a contract to whoever answers first.</p>
      <p data-reveal>It also means the number we give you is real. We&rsquo;re pricing a project we have to finish ourselves, so there&rsquo;s no incentive to promise something now and renegotiate later.</p>
      <p data-reveal><a href="/what-we-buy/">See exactly what we buy &rarr;</a></p>
    </div>
    <div data-reveal>
      <div class="ba" data-compare>
        {ba_img("before","A garage and driveway before renovation: peeling paint, a cracked dirt driveway and stored junk")}
        {ba_img("after","The same garage after renovation: repainted white with a new door and a newly poured concrete driveway")}
        <span class="ba__lbl ba__lbl--b">Before</span><span class="ba__lbl ba__lbl--a">After</span>
        <button class="ba__handle" type="button" role="slider" tabindex="0"
          aria-label="Compare before and after" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"></button>
      </div>
      <p class="small" style="margin-top:12px">Drag to compare. The same garage and driveway, the day we bought it and the day we finished.</p>
    </div>
  </div>
</section>

<section class="band paper" id="offer">
  <div class="shell shell--narrow" style="text-align:center">
    <p class="eyebrow" data-reveal>Start here</p>
    <h2 class="h-sect" data-reveal style="margin-inline:auto">Where&rsquo;s the house?</h2>
    <p class="lede" data-reveal style="margin-inline:auto">That&rsquo;s the only question we need to begin. No obligation, and nobody else gets your information.</p>
    <form class="lead-mini lead-mini--wide" action="/contact/" method="get" data-reveal>
      <label class="sr-only" for="hero-address">Property address</label>
      <input type="text" id="hero-address" name="address" placeholder="Property address"
        autocomplete="street-address">
      <button class="btn btn--primary btn--lg" type="submit">Get my offer</button>
    </form>
    <p class="hero__alt" data-reveal style="margin-top:16px"><a href="/how-it-works/">Or see how the process works first</a></p>
  </div>
  <div class="shell" style="margin-top:clamp(40px,5vw,60px)">
    <div class="trust trust--band" data-reveal>
      <div class="trust__i"><span class="trust__k">Since 2021</span><span class="trust__v">Buying and renovating across Northern California</span></div>
      <div class="trust__i"><span class="trust__k">Four counties</span><span class="trust__v">Sacramento to Bakersfield</span></div>
      <div class="trust__i"><span class="trust__k">~14 days</span><span class="trust__v">Typical time from first call to close</span></div>
      <div class="trust__i"><span class="trust__k">No assignments</span><span class="trust__v">We don&rsquo;t sell your contract to somebody else</span></div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="shell">
    <p class="eyebrow" data-reveal>How it works</p>
    <h2 class="h-sect" data-reveal>Three steps, and a number you can check.</h2>
    <div class="grid grid--3" style="margin-top:46px">
      <div data-reveal><span class="step__n">Step 01</span><h3 class="h-card">Tell us the situation</h3><p>A conversation, not a pitch. What the house is, what&rsquo;s going on, what you&rsquo;d want to happen. No pressure and no countdown.</p></div>
      <div data-reveal data-reveal-delay="90"><span class="step__n">Step 02</span><h3 class="h-card">One walkthrough</h3><p>We come look at it in person. You don&rsquo;t clean, repair, or move anything. It takes about half an hour.</p></div>
      <div data-reveal data-reveal-delay="180"><span class="step__n">Step 03</span><h3 class="h-card">One honest number</h3><p>With the math shown. Take it, leave it, or take it to somebody else to check.</p></div>
    </div>
    <div class="btnrow"><a class="btn btn--ghost" href="/how-it-works/">The full process</a></div>
  </div>
</section>

<section class="band--tight band dark">
  <div class="shell quote">
    <p class="tagline serif" data-reveal>Every situation has a way forward.</p>
    <p class="quote__proof" data-reveal>We don&rsquo;t assign contracts. If it doesn&rsquo;t close, we buy it ourselves.</p>
    <p class="quote__attr" data-reveal>Peter Eberhardt &middot; Founder</p>
  </div>
</section>

<section class="band">
  <div class="shell split">
    <div>
      <p class="eyebrow" data-reveal>Who you&rsquo;re dealing with</p>
      <h2 class="h-sect" data-reveal>Founder&#8209;led, with a team behind every deal.</h2>
      <p data-reveal style="margin-top:22px">HARDT was founded on a simple belief: homeowners in difficult situations deserve to be treated with respect, not pressure. Peter Eberhardt started the company after watching too many wholesalers take advantage of sellers already navigating foreclosure or probate, treating people as transactions instead of partners in a fair deal.</p>
      <p data-reveal>A competitive BMX racer before he was an investor, he bought his first property at twenty-two and has been renovating houses across these counties since. His eyes are on every house, with a team behind him that gets it done.</p>
      <div class="btnrow"><a class="btn btn--ghost" href="/about/">About us</a></div>
    </div>
    <div data-reveal>{pic("portrait","Peter Eberhardt, founder of HARDT","media media--4x5",tag="Portrait to be shot",w=900,h=1150)}</div>
  </div>
</section>

{HOME_EXTRA}

{cta("Tell us about the house.", "Three questions, no obligation, and nobody else gets your information.")}
"""))

# ══════════════════════════════════════════════ HOW IT WORKS
HOW_FAQ = [
        ("Do I need to clean or repair anything first?",
         "<p>No. Leave it exactly as it is. You don't need to clear the house out, fix anything, or stage it. If there are contents you don't want, leave those too. We handle it.</p>"),
        ("How is the number worked out?",
         "<p>We look at what the house is worth once it's renovated, subtract what the renovation actually costs, subtract the cost of holding and reselling it, and leave a margin. We show you those figures. If you want to take them to an agent or a contractor to check, that's a reasonable thing to do.</p>"),
        ("How fast can this close?",
         "<p>Around two weeks is typical from the first call. Faster is sometimes possible. Slower is completely fine. If you need sixty days to find your next place, we set the date for sixty days.</p>"),
        ("What does it cost me?",
         "<p>Nothing. No commission, no fees to us, and we cover standard closing costs. What we offer is what you walk away with, minus anything owed on the property such as a mortgage payoff or liens.</p>"),
        ("Am I committed once I send the form?",
         "<p>No. Sending the form starts a conversation. You're not committed to anything until you sign a purchase agreement, and you can stop at any point before that without owing anyone an explanation.</p>"),
]
P.append(dict(
    url="/how-it-works/", active="/how-it-works/",
    trail=[("/how-it-works/", "How it works")],
    title="How Selling Your House to HARDT Works, Step by Step",
    desc="A conversation, one walkthrough, one number with the math shown. Typical close is about 14 days, and the date is yours. No repairs and no showings.",
    faq=HOW_FAQ,
    body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>The process</p>
    <h1 class="h-sect" data-reveal>No pressure, no repairs, and a number with the math shown.</h1>
    <p class="lede" data-reveal>Most people who call have never sold a house this way before. Here is exactly what happens, step by step, so there are no surprises.</p>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell">
    <div class="grid grid--2" style="align-items:start">
      <div data-reveal>
        <span class="step__n">Step 01</span><h2 class="h-card" style="font-size:1.5rem">You tell us the situation</h2>
        <p>Call, text, or send the form. We talk for ten minutes about the house and what's going on around it: a probate, a tenant, a job in another state, a repair bill you don't want.</p>
        <p>This is a conversation, not a qualification script. If it becomes clear a cash sale isn't your best move, we'll say so on this call rather than three weeks from now.</p>
      </div>
      <div data-reveal data-reveal-delay="90">
        <span class="step__n">Step 02</span><h2 class="h-card" style="font-size:1.5rem">One walkthrough, about half an hour</h2>
        <p>We come and look at the house in person, not an inspector, not a photographer, not a team. You don't clean, fix, or move anything, and you don't need to be embarrassed about any of it. We've seen houses in every condition there is.</p>
        <p>If the property is tenant-occupied we work around the tenant's schedule and their legal notice period.</p>
      </div>
      <div data-reveal>
        <span class="step__n">Step 03</span><h2 class="h-card" style="font-size:1.5rem">One number, and the math behind it</h2>
        <p>Usually within a day. You get the figure and the reasoning: what we think it's worth finished, what the work costs, what holding and reselling costs, and the margin left over.</p>
        <p>Take it, leave it, or take it to an agent for a second opinion. It doesn't expire because a timer ran out.</p>
      </div>
      <div data-reveal data-reveal-delay="90">
        <span class="step__n">Step 04</span><h2 class="h-card" style="font-size:1.5rem">You pick the closing date</h2>
        <p>We open escrow with a title company and they handle the money and the paperwork. Title gets cleared. That's their job and ours, not yours.</p>
        <p>About two weeks is typical. If you need longer to sort out your next place, say so and we set the date around you.</p>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <h2 class="h-sect" data-reveal>What you don&rsquo;t have to do</h2>
    <div class="figrow" style="margin-top:36px" data-reveal>
      <div><p class="h-kicker">No repairs</p><p class="small">Not the roof, not the plumbing, not the thing the last inspector flagged.</p></div>
      <div><p class="h-kicker">No cleaning out</p><p class="small">Take what you want. Leave the rest, including furniture and everything in the garage.</p></div>
      <div><p class="h-kicker">No showings</p><p class="small">One visit from one person. No lockbox, no strangers walking through on a Sunday.</p></div>
      <div><p class="h-kicker">No commissions</p><p class="small">There's no agent in the middle, so there's no commission coming out of your number.</p></div>
      <div><p class="h-kicker">No financing risk</p><p class="small">No lender means no appraisal gap and no loan falling through a week before closing.</p></div>
      <div><p class="h-kicker">No assignment</p><p class="small">Your contract doesn't get sold to a stranger. If it doesn't close, we buy it ourselves.</p></div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Questions people actually ask</p>
    <h2 class="h-sect" data-reveal>Straight answers.</h2>
    <div style="margin-top:38px" data-reveal>{faq_block(HOW_FAQ)}</div>
  </div>
</section>

{cta("Ready to see a number?", "Send the address and we'll come look at it in person.")}
"""))

# ══════════════════════════════════════════════ WHAT WE BUY
P.append(dict(
    url="/what-we-buy/", active="/what-we-buy/",
    trail=[("/what-we-buy/", "What we buy")],
    title="What We Buy, and What We Don't | HARDT",
    desc="Single and multi-family up to about $1.2M, in any condition, across three Northern California counties. Our buying criteria, published in full.",
    body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>Straight answers</p>
    <h1 class="h-sect" data-reveal>What we buy, and what we don&rsquo;t.</h1>
    <p class="lede" data-reveal>Published so you don&rsquo;t waste an afternoon finding out on a phone call. If your property falls outside this, we&rsquo;ll usually still know someone worth calling.</p>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell">
    <div class="grid grid--2">
      <div class="card" data-reveal>
        <p class="h-kicker">We buy</p>
        <ul class="checks" style="margin-top:6px">
          <li>Single family and multi&#8209;family, up to about <strong>$1.2M</strong></li>
          <li>Houses needing major work, including fire and water damage</li>
          <li>Inherited and probate property</li>
          <li>Pre&#8209;foreclosure, Notice of Default, liens and title problems</li>
          <li>Tenant&#8209;occupied rentals, mid&#8209;lease and Section 8</li>
          <li>Houses still full of contents</li>
          <li>Divorce, relocation and estate situations</li>
        </ul>
      </div>
      <div class="card" data-reveal data-reveal-delay="90">
        <p class="h-kicker" style="color:var(--gray)">We don&rsquo;t buy</p>
        <ul class="nots" style="margin-top:6px">
          <li>Anything under $100,000</li>
          <li>Houses with less than about 50% equity</li>
          <li>Subject&#8209;to deals with no equity</li>
          <li>Vacant land or lots</li>
          <li>Commercial buildings</li>
          <li>Timeshares</li>
          <li>Anything where we can&rsquo;t clear title for you</li>
        </ul>
      </div>
    </div>
    <p class="small" style="margin-top:26px;max-width:62ch">That last one matters more than it sounds. If the title can&rsquo;t be cleared, you can&rsquo;t actually sell the house to anybody, and a buyer who tells you otherwise is setting up a problem for later.</p>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>Condition is not a problem</p>
    <h2 class="h-sect" data-reveal>&ldquo;As&#8209;is&rdquo; means what it says.</h2>
    <div class="grid grid--3" style="margin-top:42px">
      <div class="card" data-reveal><h3 class="h-card">Structural and systems</h3><p>Foundation movement, roof at end of life, failed plumbing or electrical, an HVAC that hasn&rsquo;t run in years.</p></div>
      <div class="card" data-reveal data-reveal-delay="80"><h3 class="h-card">Damage</h3><p>Fire, water, mould, storm damage, or a house that&rsquo;s simply sat empty for a long time.</p></div>
      <div class="card" data-reveal data-reveal-delay="160"><h3 class="h-card">Contents</h3><p>Full garages, full rooms, a lifetime of belongings. Take what matters to you and leave the rest.</p></div>
      <div class="card" data-reveal><h3 class="h-card">Permits</h3><p>Unpermitted additions, converted garages, work a previous owner did over a weekend in 1988.</p></div>
      <div class="card" data-reveal data-reveal-delay="80"><h3 class="h-card">Occupancy</h3><p>Tenants who are staying, tenants who won&rsquo;t leave, family members living there, or squatters.</p></div>
      <div class="card" data-reveal data-reveal-delay="160"><h3 class="h-card">Paperwork</h3><p>Probate, liens, back taxes, a Notice of Default, or heirs who don&rsquo;t entirely agree with each other.</p></div>
    </div>
  </div>
</section>

{cta("Not sure if yours fits?", "Send it over. A ten minute call costs you nothing and we'll tell you straight.")}
"""))

# ══════════════════════════════════════════════ AREAS
P.append(dict(
    url="/areas/", active="/areas/",
    trail=[("/areas/", "Where we buy")],
    title="Where We Buy: Three Northern California Counties | HARDT",
    desc="HARDT buys houses across Sacramento, San Joaquin, Fresno and Kern counties, from the capital region down the valley, with every walkthrough done in person.",
    body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>Where we buy</p>
    <h1 class="h-sect" data-reveal>Four counties, and we drive to all of them.</h1>
    <p class="lede" data-reveal>We&rsquo;ll drive about four hours for a walkthrough, which covers everything from Sacramento down the valley to Bakersfield.</p>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell">
    <div class="grid grid--2">
      {"".join(f'''<a class="county" href="/{s}/" data-reveal data-reveal-delay="{i*80}" style="padding:0;overflow:hidden">
        {pic(f"county-{img}", f"A residential street in {n}", "media media--4x3", w=1000, h=750)}
        <div style="padding:26px 28px"><p class="county__name">{n}</p><p class="county__cities">{c}</p>
        <span class="card__link" style="margin-top:14px;display:inline-block">Selling in {n.replace(" County","")}</span></div></a>''' for i,(s,n,img,c) in enumerate(COUNTIES))}
    </div>
  </div>
</section>

<section class="band band--tight">
  <div class="shell shell--narrow" data-reveal>
    <h2 class="h-sect">What it costs to transfer a house here</h2>
    {answer("Documentary transfer tax is $1.10 per $1,000 of price across all four "
            "counties. Two cities add their own on top: the City of Sacramento charges "
            "$2.75 per $1,000 and Stockton $0.55 per $1,000. Fresno County adds nothing "
            "anywhere, and everywhere else pays the county rate alone.")}

    <p>It is a small number next to a commission, but it is the one percentage
    that exists in every sale, and which side of a city boundary a house sits
    on changes it by more than three times.</p>

    {table(f"Documentary transfer tax by location, checked {CHECKED}",
           ["Where the house is", "County", "City", "Total per $1,000", "On a $450,000 sale"],
           [["City of Sacramento", "$1.10", "$2.75", "$3.85", "$1,732.50"],
            ["Stockton", "$1.10", "$0.55", "$1.65", "$742.50"],
            ["Elk Grove, Folsom, Citrus Heights, Rancho Cordova", "$1.10", "None", "$1.10", "$495.00"],
            ["Lodi, Tracy, Manteca", "$1.10", "None", "$1.10", "$495.00"],
            ["Fresno, Clovis and all of Fresno County", "$1.10", "None", "$1.10", "$495.00"],
            ["Bakersfield and Kern towns", "$1.10", "None", "$1.10", "$495.00"],
            ["Unincorporated county", "$1.10", "None", "$1.10", "$495.00"]])}

    <p class="small">County rate is $0.55 per $500 under Revenue &amp; Taxation Code
    &sect;11911. Fresno County states that this is the only transfer tax it imposes and
    that any city tax is contained within that rate rather than added to it, so there is
    no city line anywhere in the county. The City of Sacramento levies an additional tax of .00275 of
    consideration under city code &sect;3.16.020, collected by the county at
    recording. Stockton levies $0.275 per $500 under municipal code
    &sect;3.20.020. An older figure of $3.00 per $1,000 for Stockton is sometimes
    quoted; that was a charter ordinance since replaced. Who pays the transfer
    tax is negotiable in the offer.</p>
  </div>
</section>

<section class="band">
  <div class="shell shell--narrow">
    <h2 class="h-sect" data-reveal>Places we&rsquo;d rather be honest about</h2>
    <p data-reveal style="margin-top:20px">There are communities we don&rsquo;t buy in. The Kern mountain communities are the clearest: Bear Valley Springs, Frazier Park and Pine Mountain Club behave differently enough from the valley that we&rsquo;d be guessing, and guessing with somebody&rsquo;s house is how people get hurt. The same goes for the Delta islands, where levee status and ground movement make pricing a specialist job rather than a confident one.</p>
    <p data-reveal>If that&rsquo;s where your property is, tell us anyway. We&rsquo;d rather point you to someone who actually knows that market than pretend we do.</p>
  </div>
</section>

{cta("Not sure if you're in range?", "Send the address. If it's outside what we cover, we'll tell you in one message.")}
"""))

# ══════════════════════════════════════════════ ABOUT
P.append(dict(
    url="/about/", active="/about/",
    trail=[("/about/", "About us")],
    title="About Us: The Team Behind HARDT | Northern California",
    desc="HARDT is a founder-led team that buys, renovates and rebuilds houses across Northern California, and refuses to take advantage of people having a hard year.",
    body=f"""
<section class="band band--tight">
  <div class="shell split">
    <div>
      <p class="eyebrow" data-reveal>About us</p>
      <h1 class="h-sect" data-reveal>A team built around one promise.</h1>
      <p class="lede" data-reveal>A straight answer, an honest number, and every option on the table. Everything about how we work, from who answers the phone to how the number is built, exists to keep that promise.</p>
    </div>
    <div data-reveal>{pic("portrait","Peter Eberhardt, founder of HARDT","media media--4x5",tag="Portrait to be shot",eager=True,w=900,h=1150)}</div>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell shell--narrow">
    <p class="h-kicker" data-reveal>Who we are</p>
    <div data-reveal>
      <p style="margin-top:14px">HARDT is a founder-led team. Peter walks the houses and stands behind every number. Behind him sit the people who keep a sale moving: operations support for the paperwork and scheduling, the local subcontractor crews who do the renovation work, and the title and escrow partners who get transactions closed cleanly.</p>
      <p>Small on purpose. Every house we buy is one we have to renovate ourselves, so there&rsquo;s no acquisitions floor working a script and no lead list being passed around. The person who saw your house is in the room when the offer is built.</p>
    </div>
    <div class="grid grid--2" style="margin-top:38px;max-width:640px">
      <div class="team-card" data-reveal>
        {team_shot("team-peter", "Peter Eberhardt")}
        <p class="h-card" style="margin:16px 0 2px">Peter Eberhardt</p>
        <p class="small" style="margin:0">Founder. Walks every house, builds every offer, and answers for both.</p>
      </div>
      <div class="team-card" data-reveal data-reveal-delay="80">
        {team_shot("team-frances", "Frances")}
        <p class="h-card" style="margin:16px 0 2px">Frances</p>
        <p class="small" style="margin:0">Operations. Keeps the paperwork, scheduling and escrow moving on every purchase.</p>
      </div>
    </div>
  </div>
</section>

<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="h-kicker" data-reveal>Why HARDT exists</p>
    <p data-reveal style="margin-top:14px">HARDT was founded on a simple belief: homeowners in difficult situations deserve to be treated with respect, not pressure. Peter Eberhardt started the company after watching too many wholesalers take advantage of sellers who were already navigating foreclosure, probate, or other hard circumstances, treating people as transactions instead of partners in a fair deal. He believed real estate investing could be done differently, and built HARDT to prove it.</p>
    <p data-reveal>Peter&rsquo;s path here wasn&rsquo;t conventional. Raised in the mountains of Northern California, he spent his early twenties as a competitive BMX racer, funding his training by driving for Uber and eventually buying his first property, a condo, at twenty-two. That same discipline carried into real estate: a fourplex at twenty-six, then a shift into house flipping, built up over several years in Kern County and now centred on the capital region.</p>
    <p data-reveal>What started as a way to build his own future became a mission to do the same for others. Today, Peter leads HARDT with the same principle that got him here: quiet confidence, real respect, and deals structured so that homeowners, investors and the community all come out ahead.</p>
    <p class="serif" style="font-size:1.4rem;color:var(--bronze-ink);margin-top:32px" data-reveal>Every situation has a way forward.</p>
  </div>
</section>

<section class="band dark">
  <div class="shell">
    <p class="eyebrow" data-reveal>How we operate</p>
    <h2 class="h-sect" data-reveal>Four things that don&rsquo;t change.</h2>
    <div class="grid grid--2" style="margin-top:42px">
      <div data-reveal><h3 class="h-card">You talk to us</h3><p>Every enquiry comes to our team directly. Not a call centre, not a script, and never a lead that gets sold to four investors at once.</p></div>
      <div data-reveal data-reveal-delay="80"><h3 class="h-card">We don&rsquo;t assign contracts</h3><p>Some buyers put a house under contract and then sell that contract on. We don&rsquo;t. If it doesn&rsquo;t close, we buy it ourselves.</p></div>
      <div data-reveal><h3 class="h-card">The math is shown</h3><p>You see how the number was reached: finished value, cost of work, cost of holding and reselling, margin. Check it with anyone you like.</p></div>
      <div data-reveal data-reveal-delay="80"><h3 class="h-card">Bad news arrives at the same volume</h3><p>If listing with an agent would put more money in your pocket, we&rsquo;ll say so on the first call. It costs us deals. It&rsquo;s still the right thing.</p></div>
    </div>
    <div class="btnrow"><a class="btn btn--ghost" href="/how-weve-helped/">See how this plays out</a></div>
  </div>
</section>

<section class="band">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>The business</p>
    <h2 class="h-sect" data-reveal>Plainly stated.</h2>
    <p data-reveal style="margin-top:22px">HARDT is a d/b/a of Fluid Developments LLC, operating across Sacramento, San Joaquin, Fresno and Kern counties. We buy houses with our own money, renovate them using local subcontractors, and put them back into use.</p>
    <p data-reveal>We buy as a principal for our own account. We are not a licensed real estate brokerage, we don&rsquo;t represent buyers or sellers, and we don&rsquo;t give legal, tax or financial advice. When you need that kind of advice (in a probate or a foreclosure you often do), we&rsquo;ll tell you to go get it.</p>
  </div>
</section>

{cta("Want to talk it through?", "Call us directly, or send the address and we'll come look at it.")}
"""))

# ══════════════════════════════════════════════ CONTACT
P.append(dict(
    url="/contact/", active="/contact/",
    trail=[("/contact/", "Contact")],
    title="Get Your Cash Offer | HARDT Northern California",
    desc="Three questions and we'll be in touch, usually within 15 minutes between 8am and 6pm. No obligation, no pressure, and nobody else gets your information.",
    body=f"""
<section class="band dark" id="offer">
  <div class="shell split">
    <div>
      <p class="eyebrow" data-reveal>Start here</p>
      <h1 class="h-sect" data-reveal>Tell us about the house.</h1>
      <p class="lede" data-reveal>Three questions. No obligation, no pressure, and no one else gets your information.</p>
      <ul class="rail" style="margin-top:36px" data-reveal>
        <li><strong>You talk to our team, not a call centre.</strong> Every lead comes straight to us.</li>
        <li><strong>A reply within 15 minutes</strong>, 8am&ndash;6pm. Outside those hours, first thing next morning.</li>
        <li><strong>We don&rsquo;t assign contracts.</strong> If it doesn&rsquo;t close, we buy it ourselves.</li>
        <li><strong>No countdown clocks.</strong> The offer doesn&rsquo;t expire because a timer ran out.</li>
      </ul>
      <p class="small" style="margin-top:34px">Would rather just talk? {TEL}</p>
    </div>
    <form class="form" name="hardt-lead" method="POST" data-netlify="true" netlify-honeypot="company" action="/thank-you/" data-validate data-reveal>
      <input type="hidden" name="form-name" value="hardt-lead">
      <p class="hp"><label>Leave this empty <input name="company" tabindex="-1" autocomplete="off"></label></p>
      <div class="field"><label for="address">Property address</label><span class="help">Street and city is plenty to start.</span>
        <input type="text" id="address" name="Property address" autocomplete="street-address" required></div>
      <div class="field"><label for="situation">What&rsquo;s going on with it?</label>
        <select id="situation" name="Situation" required>
          <option value="">Choose the closest one&hellip;</option>
          <option>It needs work I don&rsquo;t want to do</option>
          <option>I inherited it / it&rsquo;s in probate</option>
          <option>I&rsquo;m behind on payments</option>
          <option>It&rsquo;s a rental and I&rsquo;m done</option>
          <option>Divorce, relocation, or a life change</option>
          <option>Something else</option>
        </select></div>
      <div class="field"><label for="name">Your name</label>
        <input type="text" id="name" name="Name" autocomplete="name" required></div>
      <div class="field"><label for="phone">Phone or email</label><span class="help">Whichever you&rsquo;d rather we use.</span>
        <input type="text" id="phone" name="Phone or email" autocomplete="tel" required></div>
      <div class="field"><label for="notes">Anything else? <span style="font-weight:400;color:var(--gray)">(optional)</span></label>
        <textarea id="notes" name="Notes" rows="3"></textarea></div>
      <button class="btn btn--primary btn--lg" type="submit" style="width:100%;margin-top:6px">Get my offer</button>
      <p class="small" style="margin:16px 0 0;text-align:center">No obligation, and we never sell your information. Sending this means we may call or text you about your property; tell us to stop at any time and we will.</p>
    </form>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>The honest math</p>
    <h2 class="h-sect" data-reveal>Sometimes listing it is the better answer. When it is, we&rsquo;ll tell you.</h2>
    <p class="lede" data-reveal>A cash sale isn&rsquo;t right for every house or every person. Here&rsquo;s how we&rsquo;d think about it if it were our own family.</p>
    <div class="compare" style="margin-top:42px" data-reveal>
      <div class="compare__col">
        <p class="h-kicker" style="color:var(--bronze-ink)">List it on the open market when</p>
        <ul><li>You have the time to wait for the right buyer</li><li>The house is in good condition and doesn&rsquo;t need repairs</li><li>You want the highest gross price on paper, and you&rsquo;re fine paying commissions, title and escrow fees, and any repairs the buyer asks for out of that number</li></ul>
      </div>
      <div class="compare__col">
        <p class="h-kicker">Talk to us when</p>
        <ul><li>The house needs work you don&rsquo;t want to pay for or manage</li><li>The timeline matters more than the last few thousand dollars</li><li>There are tenants, contents, liens, or a probate in the middle of it</li><li>You want one number and one person, start to finish</li></ul>
      </div>
    </div>
  </div>
</section>


<section class="band">
  <div class="shell">
    <div class="figrow" data-reveal>
      <div><p class="h-kicker">Phone</p><p>{TEL}</p><p class="small">Call or text. It reaches us, not an answering service.</p></div>
      <div><p class="h-kicker">Email</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p class="small">Fine for documents and photos.</p></div>
      <div><p class="h-kicker">Hours</p><p>Monday&ndash;Saturday, 8am&ndash;6pm</p><p class="small">Outside those hours we&rsquo;ll reply first thing the next morning.</p></div>
    </div>
    <p class="small" style="margin-top:28px">HARDT &middot; a d/b/a of Fluid Developments LLC. We buy across Sacramento, San Joaquin, Fresno and Kern counties.</p>
  </div>
</section>
"""))

# ══════════════════════════════════════════════ SERVICES
SVC = {
 "sell-my-house-fast": dict(
   h1="Sell your house as&#8209;is, in any condition.",
   title="Sell Your House Fast As-Is in Northern California | HARDT",
   desc="Sell a house that needs work, without repairs, showings or commissions. One walkthrough, one number with the math shown, and a closing date you choose.",
   lede="Deferred maintenance, a failed inspection, damage you don't want to pay to fix. None of it disqualifies a house here.",
   body_intro="<p>The most common reason people call is simple: the house needs more work than they want to take on. Sometimes that's a roof and a kitchen. Sometimes it's a house that's been empty three years and everything in it has failed at once.</p><p>You don't need to fix any of it. We price the house as it stands today, and the work becomes our problem.</p>",
   points=["Roofs, foundations, plumbing and electrical at end of life",
           "Fire, water, mould and storm damage",
           "Unpermitted additions and converted garages",
           "Houses that have sat vacant for years",
           "Hoarding situations and full contents"],
   faq=[("Is the house too far gone?","<p>Almost certainly not. Condition changes the number, not whether we're interested. The only real disqualifiers are on our <a href=\"/what-we-buy/\">what we buy</a> page, and none of them are about condition.</p>"),
        ("Do I have to clear it out?","<p>No. Take what matters to you and leave everything else, including furniture, tools and whatever's in the garage.</p>"),
        ("Will you lowball me because it needs work?","<p>You'll see the math: finished value, cost of the work, cost of holding and reselling, and the margin. If the repair estimate looks high to you, get a contractor to check it. That's a reasonable thing to do and we'd rather you did.</p>")]),
 "inherited-house": dict(
   h1="You inherited a house. Now what?",
   title="Selling an Inherited House in California | HARDT",
   desc="Probate-fluent, patient, and willing to carry the heavy part, contents included. Sell an inherited house in Northern California without repairs or showings.",
   lede="Probate, siblings, and a house that can come with everything still in it. This is the situation we're asked about most, and the one people are least prepared for.",
   body_intro="<p>Inheriting a house usually arrives alongside a death, which means the paperwork lands at the worst possible time. Most people have never been through probate and don't know what they're allowed to do or when.</p><p>We deal with this constantly. There's rarely a rush from our side, and we're comfortable waiting for the court where waiting is what's needed.</p>",
   points=["Property still going through probate",
           "Several heirs who don't entirely agree",
           "A house full of a lifetime of belongings",
           "Out-of-state executors who can't get here",
           "Deferred maintenance from the last years of someone's life"],
   faq=[("Can I sell before probate finishes?","<p>Sometimes, depending on the authority the court has granted and how the property was held. It's a legal question, not a marketing one: the honest answer is that you should ask a probate attorney, and we'll work to whatever timeline they give you.</p>"),
        ("What about everything still in the house?","<p>Leave it. Take the things that matter to your family and we'll deal with the rest. Nobody should have to empty a parent's house on a deadline.</p>"),
        ("There are four of us and we don't agree. Can you help?","<p>We can be patient and we can put the same clear number in front of everyone, which sometimes helps. What we can't do is mediate, and if the disagreement is serious, that's a job for an attorney.</p>")],
   extra=f"""
<section class="band band--tight paper">
  <div class="shell shell--narrow" data-reveal>
    <h2>Can you sell a house that is still in probate?</h2>
    {answer("Usually yes, and often well before the estate closes. It depends on the "
            "authority the court granted the personal representative and on how title "
            "was held. With full authority a sale needs a 15-day notice to the heirs "
            "rather than a court hearing.")}

    <p>This is the question we are asked more than any other, and the honest
    answer is that it is a legal question with a real answer rather than a
    marketing one. The estate&rsquo;s attorney settles it in one conversation. What we
    can tell you is that waiting for a probate to finish before even starting to
    think about the house is almost always unnecessary, and that the months
    spent waiting are months the estate pays for.</p>

    <h2>You may not need a full probate at all</h2>
    {answer("California law changed in April 2025. A decedent&rsquo;s primary residence worth "
            "up to $750,000 can now pass by court petition under Probate Code &sect;13151 "
            "without full administration, and smaller estates can use an affidavit "
            "under &sect;13100.")}

    {table("Routes that avoid full probate administration",
           ["Route", "Covers", "Limit"],
           [["Primary residence petition (&sect;13151)", "The decedent&rsquo;s own home", "$750,000 gross value"],
            ["Small-estate affidavit (&sect;13100)", "Real and personal property", "$208,850 for deaths from 1 Apr 2025"],
            ["Full administration", "Anything above those", "No limit"]])}

    <p>Both routes need 40 days to have passed since the death, and both are
    measured by gross value rather than equity. In Sacramento, San Joaquin and
    Kern counties a great many estate houses sit under the $750,000 line, which
    makes this worth checking before anyone resigns themselves to a year of
    court dates. We wrote the whole thing up in
    <a href="/resources/small-estate-options/">can you skip probate
    altogether?</a></p>

    <h2>Where probate is heard in the counties we buy in</h2>
    <p>Each of these catches people out, because none of them is the courthouse
    you would guess.</p>

    {table("Probate venue by county",
           ["County", "Where probate is heard"],
           [["Sacramento", "William R. Ridgeway Family Relations Courthouse, Power Inn Road. Records and kiosks in Room 214, photo ID required"],
            ["San Joaquin", "Stockton, East Weber Avenue. The court warns of an e-filing backlog and asks for in-person filing inside 30 days of a hearing"],
            ["Fresno", "B.F. Sisk Courthouse, 1130 O Street, third floor. The probate clerk closes at 3pm, and noon on Friday"],
            ["Kern", "The Juvenile Justice Center on College Avenue, Bakersfield"]])}

    <h2>What we actually take off your hands</h2>
    <p>The house does not need to be emptied, cleaned, repaired or shown. We buy
    contents in place as a matter of routine: furniture, the garage, the
    paperwork, the decades of it. Take the photographs and the few things that
    matter to your family, by one trip or a shipping box, and leave the rest
    where it sits. For an executor managing this from another state, that is
    usually the difference between several trips and none.</p>

    <p>We also work to the court&rsquo;s calendar rather than asking the estate to work
    to ours. If the attorney says the notice period runs to the end of the
    month, the closing goes after it. We would rather hold a number for eight
    weeks than put an estate under a deadline it did not choose.</p>

    {related([("/resources/small-estate-options/", "Can you skip probate altogether?"),
              ("/resources/full-vs-limited-authority/", "Full authority vs limited authority"),
              ("/resources/probate-timeline/", "The California probate timeline"),
              ("/resources/probate-referee/", "The probate referee and date-of-death value"),
              ("/resources/multiple-heirs/", "When the heirs do not agree"),
              ("/resources/prop-19/", "Prop 19 and the house you inherited")],
             title="Probate guides")}
  </div>
</section>
"""),
 "stop-foreclosure": dict(
   h1="A Notice of Default isn&rsquo;t the end of the road.",
   title="Facing Foreclosure in Northern California? | HARDT",
   desc="Understand the California trustee-sale timeline and every option open to you, including those that don't involve selling. Straight information, no pressure.",
   lede="If you're behind on payments, the most valuable thing you can have right now is accurate information about your options, not another offer.",
   body_intro="<p>People in this situation usually get a stack of letters and a lot of pressure. What they rarely get is a plain explanation of how the process actually works and how much time is genuinely left.</p><p>So that's what this conversation is. Sometimes the answer is a reinstatement, a loan modification, or a short sale with your lender. Sometimes it's selling before the sale date. Occasionally it's letting it go, and if that's genuinely your best outcome, we'll say so.</p>",
   points=["Behind on payments but not yet in default",
           "A Notice of Default has been recorded",
           "A trustee sale date has been set",
           "Property tax arrears or a tax lien",
           "Mechanic's liens or judgments clouding title"],
   faq=[("How much time do I actually have?","<p>California's non-judicial foreclosure process runs on statutory timelines from the recording of a Notice of Default through to a trustee's sale. The specifics depend on your lender and what's already been recorded, so the first thing to do is find out exactly where in that process you are.</p>"),
        ("Will selling hurt my credit less than foreclosure?","<p>Often, yes, but this is a question for a HUD-approved housing counsellor or an attorney, not for a buyer. We're not going to advise you on your credit in order to buy your house.</p>"),
        ("Do you charge for this conversation?","<p>No, and we don't charge for anything else either. We're not foreclosure consultants and we don't take fees to help with a default. We buy houses. If buying yours is the right answer we'll make an offer; if it isn't, we'll tell you what we'd do.</p>")],
   legal="<p class=\"small\" style=\"margin-top:26px;max-width:70ch\">This page is general information, not legal or financial advice. California law regulates foreclosure consultants and equity purchasers. HARDT is not a foreclosure consultant, does not charge fees for foreclosure assistance, and buys property only as a principal. If you are facing foreclosure, speak with a HUD-approved housing counsellor or an attorney about your specific situation.</p>"),
 "sell-rental-property": dict(
   h1="Tenants in place is fine. Truly.",
   title="Sell a Rental Property With Tenants in Place | HARDT",
   desc="Sell a tenant-occupied rental in Northern California as-is: mid-lease, Section 8, deferred maintenance and all. No showings, no evictions, no repairs.",
   lede="Most buyers want the property vacant, cleaned and repaired. That means evicting someone, and it means months of work before you can even list.",
   body_intro="<p>The usual advice to a landlord who wants out is to get the tenant out first. That's slow, expensive, and hard on somebody who probably hasn't done anything wrong.</p><p>We buy occupied. The tenancy transfers with the property, and in many cases the tenant simply stays, which is better for everyone and considerably faster for you.</p>",
   points=["Tenants mid-lease or month-to-month",
           "Section 8 and other assisted tenancies",
           "Non-paying tenants and eviction already in progress",
           "Years of deferred maintenance between turnovers",
           "Small multi-family and duplexes"],
   faq=[("Do I have to evict anyone first?","<p>No. We'd generally rather you didn't. We buy the property with the tenancy in place and take on the landlord's obligations at close.</p>"),
        ("What if the tenant won't allow a walkthrough?","<p>We work within the notice period the law requires and around the tenant's schedule. If access genuinely can't be arranged we can often work from what you can tell us plus exterior condition.</p>"),
        ("What about the security deposit and prepaid rent?","<p>Handled through escrow as part of closing, the same as any other credit or proration. It doesn't come out of your pocket at the table.</p>")]),
}

for slug, label, longname in SERVICES:
    d = SVC[slug]
    others = "".join(
        f'<a class="card" href="/{s2}/"><h3 class="h-card">{n2}</h3><span class="card__link">Read more</span></a>'
        for s2, n2, _ in SERVICES if s2 != slug)
    counties = "".join(f'<a class="pill" href="/{s2}/{slug}/" style="text-decoration:none">{n2}</a>'
                       for s2, n2, _, _ in COUNTIES)
    P.append(dict(
        url=f"/{slug}/", trail=[(f"/{slug}/", label)], title=d["title"], desc=d["desc"],
        service=longname, faq=d["faq"],
        body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>{label}</p>
    <h1 class="h-sect" data-reveal>{d['h1']}</h1>
    <p class="lede" data-reveal>{d['lede']}</p>
    <div class="btnrow" data-reveal><a class="btn btn--primary" href="/contact/">Get my offer</a>{TEL}</div>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell split">
    <div data-reveal>{d['body_intro']}</div>
    <div data-reveal>
      <p class="h-kicker">Situations we see</p>
      <ul class="checks">{"".join(f"<li>{x}</li>" for x in d['points'])}</ul>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>How it goes</p>
    <h2 class="h-sect" data-reveal>The same three steps, whatever the situation.</h2>
    <div class="figrow" style="margin-top:36px" data-reveal>
      <div><p class="h-kicker">01 &middot; The conversation</p><p class="small">Ten minutes on the phone. What the property is and what's happening around it.</p></div>
      <div><p class="h-kicker">02 &middot; One walkthrough</p><p class="small">Half an hour, in person, no cleaning or repairs first.</p></div>
      <div><p class="h-kicker">03 &middot; One number</p><p class="small">With the math shown, and a closing date you choose.</p></div>
    </div>
    {d.get('legal','')}
  </div>
</section>
{d.get('extra','')}

<section class="band dark">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Questions</p>
    <h2 class="h-sect" data-reveal>Straight answers.</h2>
    <div style="margin-top:38px" data-reveal>{faq_block(d['faq'])}</div>
  </div>
</section>

<section class="band paper">
  <div class="shell">
    <p class="eyebrow" data-reveal>Where</p>
    <h2 class="h-sect" data-reveal>We handle this across all four counties.</h2>
    <p style="margin-top:20px" data-reveal>{counties}</p>
    <p class="eyebrow" style="margin-top:48px" data-reveal>Other situations</p>
    <div class="grid grid--3" style="margin-top:16px">{others}</div>
  </div>
</section>

{cta("Tell us about the property.", "Three questions, no obligation, and you talk to us directly.")}
"""))

# ══════════════════════════════════════════════ COUNTIES
CTY = {
 "sacramento-county": ("our home county",
   "Sacramento County is the centre of where we work now. Anything here is a short drive and usually a same-week walkthrough.",
   "The old annexed neighbourhoods, Land Park, Curtis Park, Tahoe Park and East Sacramento, are a different housing market from Elk Grove or Folsom, and they need completely different work. The number reflects which one you actually have. One local note worth knowing early: flood designation is set parcel by parcel here, and in the Natomas Basin a lender may still require flood insurance. It doesn't stop us. It is a common reason a financed sale stalls."),
 "san-joaquin-county": ("down the valley",
   "Stockton, Lodi, Tracy and Manteca are an easy run from the capital region, and we are down there regularly.",
   "This county is several markets wearing one name: pre-war central Stockton, the post-war ranch rings, old in-town Lodi, and newer commuter tract in Tracy and Mountain House. Water is the thread that runs through all of it. Delta levee designation drives insurability, peat ground moves foundations, and the unincorporated parcels run on wells and septic. Those are the things that end conventional sales here."),
 "fresno-county": ("the middle of the valley",
   "Fresno sits in the middle of everything we cover, which makes it an easy run from either end and the county we can usually get to soonest after a call.",
   "Fresno rewards knowing which of its three eras you are standing in. A Tower District bungalow and a post-war tract house off Shaw and a newer place in Clovis are three different repair bills wearing the same square footage, and pricing them the same way is how people get the number wrong. Two local notes worth having early: out in the county, a parcel on a domestic well needs that well tested before anyone talks price, because the subbasins here are critically overdrafted; and inside the city, rental property has to be on the city register, which an out-of-area owner often discovers late."),
 "kern-county": ("the south end",
   "Bakersfield and the surrounding towns are the southern end of what we cover, and a good deal of our renovation history is there. It is a long drive now, and we still make it.",
   "Kern is where much of our renovation work has been done. Prices are lower than the capital region, which changes the arithmetic on what is worth doing to a house: a full renovation that pencils in Sacramento may not pencil in Wasco, and the other way round."),
}

for slug, name, img, cities in COUNTIES:
    kicker, intro, local = CTY[slug]
    cfaq = [(f"Which {name.replace(' County','')} cities do you buy in?",
             f"<p>{cities}, plus the smaller communities around them. If you're not sure whether you're in range, send the address and we'll tell you in one message.</p>"),
            ("Do you buy houses that need work here?",
             "<p>Yes. That's most of what we do. Condition changes the number, not whether we're interested.</p>"),
            ("How quickly can you see the property?",
             "<p>Usually within a day or two, since this is home.</p>" if slug=="san-diego-county"
             else "<p>Usually within a few days. We batch trips to the area, so tell us your timing and we will work around it.</p>")]
    short = name.replace(" County", "")
    # Situation cards on a county hub link to that county's matrix pages —
    # the hub is the county's front door, the matrix pages are the rooms.
    svc_cards = "".join(
        f'<a class="card" href="/{slug}/{s2}/"><h3 class="h-card">{n2}</h3><span class="card__link">In {short}</span></a>'
        for s2, n2, _ in SERVICES)
    r = RESEARCH[slug]
    local_cards = "".join(
        f'<div class="card" data-reveal><p class="h-kicker">{r[k]["h"]}</p><p>{r[k]["html"]}</p></div>'
        for k in ("recorder", "dtt", "probate", "stock", "killers"))
    P.append(dict(
        url=f"/{slug}/", trail=[("/areas/", "Where we buy"), (f"/{slug}/", name)],
        title=f"We Buy Houses in {name}, CA | HARDT",
        desc=f"Sell as-is anywhere in {name}. No repairs, no showings, no commissions, and we never assign your contract. One walkthrough, one honest number.",
        og=og_img(f"og-{slug}"),
        ogalt=f"HARDT. We buy houses in {name}, as-is.",
        faq=cfaq,
        body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>{kicker}</p>
    <h1 class="h-sect" data-reveal>We buy houses in {name}.</h1>
    <p class="lede" data-reveal>{intro}</p>
    <div class="btnrow" data-reveal><a class="btn btn--primary" href="/contact/">Get my offer</a>{TEL}</div>
  </div>
</section>

<section class="band--tight">
  <div class="shell">
    <div data-reveal>{pic(f"county-{img}", f"A residential street in {name}", "media media--wide", tag="Illustration &middot; local photography to come", eager=True, w=1400, h=640)}</div>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell split">
    <div data-reveal>
      <p class="h-kicker">Cities we cover</p>
      <p>{cities}.</p>
      <p class="small">Not listed? Send the address anyway. The line on a map matters less than the drive.</p>
    </div>
    <div data-reveal>
      <p class="h-kicker">What&rsquo;s different here</p>
      <p>{local}</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>The local details</p>
    <h2 class="h-sect" data-reveal>How {short} actually works when you sell.</h2>
    <p class="lede" data-reveal>The courthouse, the recorder, the tax line and the housing stock: the specifics that decide how a {short} sale really goes.</p>
    <div class="grid grid--2" style="margin-top:42px">{local_cards}</div>
    {sources_line(slug)}
    <div style="margin-top:8px" data-reveal>{related(
        [(f"/{s2}/", f"Selling a house in {n2}") for s2, n2, _, _ in COUNTIES if s2 != slug]
        + [("/resources/small-estate-options/", "Can you skip probate altogether?"),
           ("/areas/", "Every city we buy in")],
        title="Elsewhere we buy")}</div>
  </div>
</section>

<section class="band paper">
  <div class="shell">
    <p class="eyebrow" data-reveal>Situations</p>
    <h2 class="h-sect" data-reveal>What we handle in {short}.</h2>
    <div class="grid grid--4" style="margin-top:42px">{svc_cards}</div>
  </div>
</section>

<section class="band dark">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>{short} questions</p>
    <h2 class="h-sect" data-reveal>Straight answers.</h2>
    <div style="margin-top:38px" data-reveal>{faq_block(cfaq)}</div>
  </div>
</section>

{cta(f"Have a house in {short}?", "Send the address and we'll come look at it in person.")}
"""))

# ══════════════════════════════════════════════ COUNTY × SERVICE MATRIX
# The ranking engine: /{county}/{service}/. Copy lives in tools/matrix.py,
# local facts in tools/research.py — every figure sourced and dated.
CTY_BY_SLUG = {s: (n, img, cities) for s, n, img, cities in COUNTIES}
SVC_BY_SLUG = {s: (label, longname) for s, label, longname in SERVICES}

for (cslug, sslug), d in M.items():
    cname, cimg, ccities = CTY_BY_SLUG[cslug]
    slabel, slongname = SVC_BY_SLUG[sslug]
    cshort = cname.replace(" County", "")
    r = RESEARCH[cslug]

    # Four local-fact cards: the three the entry chose, plus the most
    # relevant remaining dimension (probate only where already chosen).
    fkeys = list(d["facts"])
    for k in ("recorder", "dtt", "stock", "killers"):
        if k not in fkeys and len(fkeys) < 4:
            fkeys.append(k)
    fact_cards = "".join(
        f'<div class="card" data-reveal><p class="h-kicker">{r[k]["h"]}</p><p>{r[k]["html"]}</p></div>'
        for k in fkeys)

    faqs = d["faq"] + [FAQ_EXTRA[(cslug, sslug)]]

    # Walkthrough timing is genuinely different per county — say so.
    visit = {
        "sacramento-county": "Usually within a day or two. This county is home.",
        "san-joaquin-county": "Within a few days. We batch valley trips and work around your timing.",
        "fresno-county": "Usually within a few days. Fresno is the midpoint of our territory, so it is rarely a special trip.",
        "kern-county": "We&rsquo;re in Kern regularly. Walkthroughs usually land within the week, Ridgecrest included.",
    }[cslug]

    # Service-flavoured extras: the statutory clock on foreclosure pages,
    # the tenant-rules layer on rental pages.
    narr_extra = ""
    if sslug == "stop-foreclosure":
        narr_extra = f'<p>{FORECLOSURE_STATE}</p>'
    elif sslug == "sell-rental-property":
        narr_extra = f'<p>{TENANT[cslug]}</p>'
    narr_extra += NARR_EXTRA.get((cslug, sslug), "")
    # Service-level practical note, shared across counties for one service.
    SVC_NOTE = {
        "inherited-house": (
            "<p>The single biggest fork in any California probate sale is the representative&rsquo;s "
            "authority. <strong>Full authority</strong> under the Independent Administration of Estates "
            "Act usually means the representative can sell with notice to the heirs and no court "
            "hearing; <strong>limited authority</strong> means the sale is confirmed in court, which "
            "adds weeks and an overbid step. It&rsquo;s printed on the Letters. Look before you plan, "
            "and if probate hasn&rsquo;t been opened yet, tell your attorney you&rsquo;d like full authority "
            "requested. It routinely saves an estate a month or more.</p>"),
        "sell-my-house-fast": (
            "<p>What to have handy for the first call, none of it mandatory: roughly what you owe "
            "on the house, any insurance or inspection paperwork from recent years, and a sense of "
            "your ideal date to be done. That&rsquo;s it. The walkthrough needs no preparation at all. "
            "We have seen every version of &ldquo;I didn&rsquo;t have time to clean,&rdquo; and we are not "
            "grading.</p>"),
        "sell-rental-property": (
            "<p>Paper to gather when you&rsquo;re ready: the lease or a note of the verbal terms, the "
            "deposit amount, and the last tax bill. Everything else (estoppel, prorations, the "
            "housing-authority transfer where one applies) is escrow&rsquo;s routine, not yours.</p>"),
    }
    narr_extra += SVC_NOTE.get(sslug, "")

    legal_note = ""
    if d.get("legal"):
        legal_note = ('<p class="small" style="margin-top:26px;max-width:70ch">This page is general '
          'information, not legal or financial advice. California law regulates foreclosure '
          'consultants and equity purchasers. HARDT is not a foreclosure consultant, does not '
          'charge fees for foreclosure assistance, and buys property only as a principal. If you '
          'are facing foreclosure, speak with a HUD-approved housing counsellor or an attorney '
          'about your specific situation.</p>')

    same_svc = "".join(
        f'<a class="card" href="/{c2}/{sslug}/"><h3 class="h-card">{n2.replace(" County","")}</h3>'
        f'<span class="card__link">Same situation, {n2.replace(" County","")}</span></a>'
        for c2, n2, _, _ in COUNTIES if c2 != cslug)
    other_svc = "".join(
        f'<a class="card" href="/{cslug}/{s2}/"><h3 class="h-card">{n2}</h3>'
        f'<span class="card__link">In {cshort}</span></a>'
        for s2, n2, _ in SERVICES if s2 != sslug)

    P.append(dict(
        url=f"/{cslug}/{sslug}/",
        trail=[("/areas/", "Where we buy"), (f"/{cslug}/", cname), (f"/{cslug}/{sslug}/", slabel)],
        title=d["title"], desc=d["desc"],
        service=f"{slongname} in {cname}", service_area=cname,
        og=og_img(f"og-{cslug}"),
        ogalt=f"HARDT. We buy houses in {cname}, as-is.",
        faq=faqs,
        body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>{cshort} &middot; {slabel}</p>
    <h1 class="h-sect" data-reveal>{d['h1']}</h1>
    <p class="lede" data-reveal>{d['lede']}</p>
    <div class="btnrow" data-reveal><a class="btn btn--primary" href="/contact/">Get my offer</a>{TEL}</div>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell split">
    <div data-reveal>{d['intro']}{answer(d['ans']) if d.get('ans') else ''}</div>
    <div data-reveal>
      <p class="h-kicker">Where we buy in {cshort}</p>
      <p>{ccities}, plus the smaller communities around them.</p>
      <p class="small">Not listed? Send the address anyway: the line on a map matters less than the drive.</p>
      <p class="h-kicker" style="margin-top:26px">The ground rules</p>
      <ul class="checks"><li>No repairs, no cleaning out, no showings</li>
      <li>One walkthrough, not an inspector parade</li>
      <li>One number, with the math shown</li>
      <li>We don&rsquo;t assign contracts. If it doesn&rsquo;t close, we buy it ourselves.</li></ul>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>The local details</p>
    <h2 class="h-sect" data-reveal>What&rsquo;s specific to {cshort}.</h2>
    <div class="grid grid--2" style="margin-top:42px">{fact_cards}</div>
    {sources_line(cslug, fkeys)}
  </div>
</section>

<section class="band paper">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>On the ground</p>
    <h2 class="h-sect" data-reveal>{d['narr_h']}</h2>
    <div style="margin-top:24px" data-reveal>{d['narr']}{narr_extra}</div>
    {legal_note}
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>How it goes</p>
    <h2 class="h-sect" data-reveal>The same three steps, {cshort} timing.</h2>
    <div class="figrow" style="margin-top:36px" data-reveal>
      <div><p class="h-kicker">01 &middot; The conversation</p><p class="small">Ten minutes on the phone. What the property is and what&rsquo;s happening around it. You talk to us, not a call centre.</p></div>
      <div><p class="h-kicker">02 &middot; One walkthrough</p><p class="small">{visit} Half an hour, no cleaning or repairs first.</p></div>
      <div><p class="h-kicker">03 &middot; One number</p><p class="small">With the math shown: finished value, work budget, margin, and a closing date you choose.</p></div>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>{cshort} questions</p>
    <h2 class="h-sect" data-reveal>Straight answers.</h2>
    <div style="margin-top:38px" data-reveal>{faq_block(faqs)}</div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>Nearby</p>
    <h2 class="h-sect" data-reveal>The same situation, county by county.</h2>
    <div class="grid grid--3" style="margin-top:36px">{same_svc}</div>
    <p class="eyebrow" style="margin-top:48px" data-reveal>Other situations in {cshort}</p>
    <div class="grid grid--3" style="margin-top:16px">{other_svc}</div>
  </div>
</section>

{cta(f"Have a house in {cshort}?", "Send the address and we'll come look at it in person.")}
"""))

# ══════════════════════════════════════════════ SITUATIONS
# The ten situations from Peter's intake (05 · Target situations), written
# out properly rather than compressed into four service hubs. Peter's
# priority: lead as the party that understands the problem and is looking
# for a way through it, not as a party with an offer. Every entry names
# the situation plainly, says what we already know about it so nobody has
# to explain themselves, then states what actually happens next.
SITUATIONS = [
 ("The house needs more work than you want to take on",
  "Deferred maintenance, a failed inspection, a roof or a foundation you were quoted a number for and quietly closed the tab on. The cost is only half of it; the other half is managing contractors for months while living somewhere you were ready to leave.",
  "We buy it in the condition it is in today, and the work becomes our problem. Nothing gets fixed, cleaned or staged first.",
  "/sell-my-house-fast/", "Selling as-is"),
 ("You inherited it, and it came with everything still in it",
  "Grief and paperwork arriving together, often with siblings in three states and a house full of forty years of somebody&rsquo;s life. Probate has its own calendar and nobody hands you a map on the way in.",
  "We buy on the court&rsquo;s timeline rather than fighting it, and we take the contents with the house. You keep what matters and leave the rest exactly where it sits.",
  "/inherited-house/", "Inherited &amp; probate"),
 ("You&rsquo;re behind on payments",
  "A Notice of Default is frightening and the mail gets worse from there. Most people are told they have fewer options than they actually have, usually by someone who profits from the option they are recommending.",
  "First we tell you where you really are on the statutory clock, and what each option costs you. Sometimes that means reinstating, or a modification, or a HUD counsellor, and none of those involve us. If selling is genuinely the best of the options, we will say so plainly and buy it.",
  "/stop-foreclosure/", "Foreclosure &amp; liens"),
 ("There are tenants in it and you&rsquo;re done being a landlord",
  "Mid-lease, month-to-month, Section 8, or somebody who stopped paying in March. The usual advice is to get the place vacant first, which in California means notices, relocation payments and a wait you did not sign up for.",
  "We buy occupied. The tenancy transfers with the deed, lease, deposit and housing-authority contract included, so nobody has to be moved out for you to be finished.",
  "/sell-rental-property/", "Selling a rental"),
 ("A divorce or a separation, and the house is in the middle of it",
  "Two people who need this settled, a lender who wants one name off the loan, and a property that has to convert to a number both sides can live with. Every week it drags is another week of a conversation nobody wants.",
  "One walkthrough, one written number, and a close date you both agree to. We work with attorneys and escrow directly so the house stops being the thing you argue about.",
  "/sell-my-house-fast/", "How the sale works"),
 ("You&rsquo;re moving, and the timing does not line up",
  "A job that starts next month, family in another state, or a place you have already committed to. Listing means showings you cannot attend and a closing date you cannot control from four hundred miles away.",
  "You pick the date. Faster is possible, and slower is completely fine; if you need sixty days to get the next thing sorted, we set it for sixty days.",
  "/how-it-works/", "The process"),
 ("The house is full, and clearing it feels impossible",
  "Decades of belongings, a garage nobody has opened in years, and quotes from junk-haul companies that cost more than they should. People apologise to us for this constantly. There is nothing to apologise for.",
  "Take what matters to you and leave the rest, including the garage and the paperwork in the kitchen drawer. We have bought houses in every condition there is, and clearing them is a line in our budget rather than a favour.",
  "/what-we-buy/", "What we buy"),
 ("There has been fire or water damage",
  "Insurance adjusters, remediation quotes, and a property most retail buyers cannot get a loan on even if they wanted it. The financed buyer pool for a fire-damaged house is close to nobody.",
  "We buy with our own money, so a lender&rsquo;s condition requirements never enter into it. Damage changes the number, not whether we are interested.",
  "/what-we-buy/", "What we buy"),
 ("There is a lien, or something is wrong with the title",
  "A contractor&rsquo;s lien, unpaid property taxes, a solar or PACE assessment riding on the tax bill, an old deed of trust nobody ever released, or an heir who cannot be found. These surface late and kill ordinary sales in week four.",
  "We look for these at the start rather than discovering them in escrow, and most of them are solvable with title&rsquo;s help. The one thing we cannot do is buy a house where title can never be cleared, and we will tell you that early rather than waste your month.",
  "/stop-foreclosure/", "Liens &amp; title problems"),
 ("It is a duplex, a triplex, or a small apartment building",
  "Small multi-family carries everything a house does plus rent rolls, multiple tenancies, shared systems and a buyer pool that shrinks fast once the units are occupied or the deferred maintenance is visible.",
  "We buy multi-family up to about $1.2M, occupied, with whatever the rent roll actually looks like rather than what it should look like on paper.",
  "/sell-rental-property/", "Occupied property"),
]

_sit_html = "".join(
    f'''<article class="situation" data-reveal>
      <h2 class="h-card situation__q">{q}</h2>
      <p class="situation__know">{know}</p>
      <p class="situation__do"><strong>What happens:</strong> {do}</p>
      <p class="situation__link"><a href="{href}">{label} &rarr;</a></p>
    </article>''' for q, know, do, href, label in SITUATIONS)

P.append(dict(
    url="/situations/", trail=[("/situations/", "Situations we handle")],
    title="Situations We Handle | HARDT Northern California",
    desc="Inherited, behind on payments, tenants in place, full of contents, fire damage or a divorce. Ten situations we handle, and what happens next in each.",
    og=og_img("og-situations"),
    ogalt="HARDT. However you got here, there is a way through it.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Situations we handle</p>
    <h1 class="h-sect" data-reveal>However you got here, there is a way through it.</h1>
    <p class="lede" data-reveal>Almost nobody calls us because selling a house was the plan. Something happened first. Below are the situations we deal with constantly, written out so you can see we already understand yours before you have to explain it.</p>
    <p class="serif" data-reveal style="font-size:1.15rem;color:var(--bronze-ink);margin-top:18px">Every situation has a way forward.</p>
  </div>
</section>

<section class="band--tight" style="padding-bottom:var(--band)">
  <div class="shell shell--narrow">
    <div class="situations">{_sit_html}</div>
    <p class="small" data-reveal style="margin-top:40px">Not on this list? Call anyway. The situations that do not fit a category are usually the ones worth a conversation, and if the answer is that you should not sell to us, that is what you will hear.</p>
  </div>
</section>

{cta("Tell us what you&rsquo;re dealing with.", "Three questions, no obligation, and the first conversation is about your options rather than our offer.")}
"""))

# ══════════════════════════════════════════════ HOW WE'VE HELPED
# Story-led proof, not a portfolio. Every fact below comes from Peter's
# intake (06 · Proof and 07 · Reviews): the foreclosure save, the rescued
# close, and the high-desert buy. Property addresses are never published
# (Michael, Aug 2026), so stories are told by situation. Nothing
# is embellished; where we don't know a detail, the story doesn't claim
# one. Names are withheld until Peter confirms each person is happy to
# be named (chase item in CLIENT-ACTIONS.md). No Review/testimonial
# JSON-LD on purpose: these are our accounts, not endorsements.
P.append(dict(
    url="/how-weve-helped/",
    trail=[("/how-weve-helped/", "How we've helped")],
    title="How We've Helped Homeowners | HARDT Real Estate",
    desc="Real situations we've been part of: a homeowner who kept his house, a sale that was falling apart, a house 250 miles from anywhere. Told plainly, not as ads.",
    og=og_img("og-helped"),
    ogalt="HARDT. Houses we bought, fixed, and put back into use.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>How we&rsquo;ve helped</p>
    <h1 class="h-sect" data-reveal>Some situations we&rsquo;ve been part of.</h1>
    <p class="lede" data-reveal>Most people who call us are somewhere in the middle of a hard year. These are a few of the situations we&rsquo;ve helped with, told the way they actually went. No names until each person has said they&rsquo;re comfortable being named, and no dressing anything up.</p>
    <p class="serif" data-reveal style="font-size:1.15rem;color:var(--bronze-ink);margin-top:18px">Every situation has a way forward.</p>
  </div>
</section>

<section class="band paper">
  <div class="shell shell--narrow">
    <p class="h-kicker" data-reveal>Behind on payments, auction date approaching</p>
    <h2 class="h-card" data-reveal style="font-size:1.5rem">He kept his house.</h2>
    <div data-reveal>
      <p style="margin-top:14px">A homeowner came to us in default, with the foreclosure clock already running. The easy thing, and the profitable thing, would have been to buy the house.</p>
      <p>It wasn&rsquo;t the right answer. Once we walked through his numbers and his options together, there was a route that let him catch up and stay. We helped him take it.</p>
      <p>He still lives there. We never bought anything, and that&rsquo;s the point: the first conversation is about your options, not our offer. Sometimes the way forward doesn&rsquo;t involve us, and we&rsquo;ll be the ones to say so.</p>
    </div>
    <p class="small" data-reveal style="margin-top:10px">If you&rsquo;re behind on payments, start with <a href="/resources/notice-of-default/">what a Notice of Default actually means</a>. It&rsquo;s free and it applies whether or not you ever talk to us.</p>
  </div>
</section>

<section class="band">
  <div class="shell shell--narrow">
    <p class="h-kicker" data-reveal>A sale collapsing a week before closing</p>
    <h2 class="h-card" data-reveal style="font-size:1.5rem">The buyer fell through. We closed anyway.</h2>
    <div data-reveal>
      <p style="margin-top:14px">The seller had a deal in hand, and the deal was dying. The buyer who&rsquo;d put the house under contract couldn&rsquo;t perform, which usually means the seller starts over from zero: new listing, new waiting, new uncertainty, with whatever deadline pushed them to sell still ticking.</p>
      <p>We stepped in, bought the house ourselves, and closed. The seller got the exit he&rsquo;d already planned around instead of a restart.</p>
      <p>This is what &ldquo;we don&rsquo;t assign contracts&rdquo; means in practice. When we sign, we&rsquo;re the ones on the hook to finish, That house is one we&rsquo;ve since renovated and put back into use.</p>
    </div>
  </div>
</section>

<section class="band paper">
  <div class="shell shell--narrow">
    <p class="h-kicker" data-reveal>A long way from anywhere</p>
    <h2 class="h-card" data-reveal style="font-size:1.5rem">Nobody else would make the drive.</h2>
    <div data-reveal>
      <p style="margin-top:14px">Some houses sit where the usual buyers don&rsquo;t bother going. This one was out in the high desert, a long drive from the coastal markets where most cash buyers concentrate, and the kind of address that gets lowballed by mail and then ignored in person.</p>
      <p>We drove up, walked it, and bought it from its owner directly. Then we renovated it, the same as we do everywhere else. Distance changes the drive time, not the standard of work and not how straight the number is.</p>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="shell split">
    <div>
      <p class="eyebrow" data-reveal>Before and after</p>
      <h2 class="h-sect" data-reveal>The work is the proof.</h2>
      <p data-reveal style="margin-top:20px">Every house we buy gets renovated and put back into use. Drag the slider: this is the part of the business we&rsquo;re actually in.</p>
      <p data-reveal class="small">The same garage and driveway, the day we bought it and the day we finished.</p>
    </div>
    <div data-reveal>
      <div class="ba" data-compare>
        {ba_img("before","A garage and driveway before renovation: peeling paint, a cracked dirt driveway and stored junk")}
        {ba_img("after","The same garage after renovation: repainted white with a new door and a newly poured concrete driveway")}
        <span class="ba__lbl ba__lbl--b">Before</span><span class="ba__lbl ba__lbl--a">After</span>
        <button class="ba__handle" type="button" role="slider" tabindex="0"
          aria-label="Compare before and after" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50"></button>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell">
    <p class="eyebrow" data-reveal>The work</p>
    <h2 class="h-sect" data-reveal>What the house looks like when we&rsquo;re done.</h2>
    <p class="lede" data-reveal>Whatever the situation was, it ends the same way: a house somebody wants to live in again. We don&rsquo;t publish addresses, so this is the work rather than a list of properties.</p>
    <div class="showcase" style="margin-top:42px">{showcase()}</div>
  </div>
</section>

{cta("In the middle of something like this?", "Tell us the situation. The first conversation is about your options, not our offer.")}
"""))

# ══════════════════════════════════════════════ LEGAL
LEGAL = {
 "privacy": ("Privacy Policy", "How HARDT collects, uses and protects the information you send through this website.", f"""
<p>HARDT, a d/b/a of Fluid Developments LLC, operates this website. This policy explains what we collect and what we do with it.</p>
<h2 class="h-card" style="margin-top:34px">What we collect</h2>
<p>Only what you send us: the property address, the situation you select, your name, a phone number or email address, and any notes you add. We also collect standard analytics such as pages viewed and approximate location, which is not tied to your name.</p>
<h2 class="h-card" style="margin-top:30px">What we do with it</h2>
<p>We use it to contact you about your property and to prepare an offer. That's it.</p>
<h2 class="h-card" style="margin-top:30px">What we don't do</h2>
<p><strong>We do not sell your information, and we do not share it with other investors or lead buyers.</strong> This is common practice in our industry and we don't do it. We share information only with the parties needed to complete a transaction you have chosen to proceed with: a title company, an escrow officer, and where the law requires it.</p>
<h2 class="h-card" style="margin-top:30px">Your rights in California</h2>
<p>Under the CCPA and CPRA you can ask what personal information we hold about you, ask us to delete it, and ask us to correct it. We don't sell personal information, so there is nothing to opt out of on that front. To make a request, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2 class="h-card" style="margin-top:30px">Contact by phone and text</h2>
<p>If you give us a phone number we may call or text you about your property. You can tell us to stop at any time and we will.</p>
<h2 class="h-card" style="margin-top:30px">Cookies</h2>
<p>We use minimal analytics cookies to understand which pages are useful. We do not run advertising trackers on this site.</p>
<p class="small" style="margin-top:34px">Questions about any of this: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
 "terms": ("Terms of Use", "Terms governing use of the HARDT website, including our position as a principal buyer rather than a licensed brokerage.", f"""
<p>By using this website you agree to these terms.</p>
<h2 class="h-card" style="margin-top:34px">Who we are</h2>
<p>HARDT is a d/b/a of Fluid Developments LLC, operating in Northern California. <strong>We buy property as a principal for our own account.</strong> We are not a licensed real estate brokerage, we do not represent buyers or sellers in transactions, and we do not act as agents for anyone.</p>
<h2 class="h-card" style="margin-top:30px">Not advice</h2>
<p>Nothing on this site is legal, tax, financial or real estate advice. Content about probate, foreclosure, liens and title is general information and your situation will differ. Consult a qualified attorney, tax professional or HUD-approved housing counsellor about your circumstances.</p>
<h2 class="h-card" style="margin-top:30px">No offer is made here</h2>
<p>Nothing on this website constitutes an offer to purchase any property. Any offer will be made in writing, specific to a property, after a conversation and a walkthrough.</p>
<h2 class="h-card" style="margin-top:30px">Accuracy</h2>
<p>We work to keep this site accurate and current, but we make no warranty that it is free of errors. Market information changes.</p>
<h2 class="h-card" style="margin-top:30px">Your submissions</h2>
<p>When you send information through a form you confirm it is accurate to the best of your knowledge and that you have the authority to discuss the property.</p>
<p class="small" style="margin-top:34px">Governed by the laws of the State of California. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
 "accessibility": ("Accessibility", "Our commitment to WCAG 2.1 AA, what we've done to meet it, and how to tell us when we've fallen short.", f"""
<p>People reach this site in difficult circumstances, sometimes on an old phone and sometimes at two in the morning. It should work for everyone.</p>
<h2 class="h-card" style="margin-top:34px">The standard we build to</h2>
<p>We target <strong>WCAG 2.1 Level AA</strong>.</p>
<h2 class="h-card" style="margin-top:30px">What that means here</h2>
<ul class="checks" style="margin-top:14px">
  <li>Every text and background pairing on this site is tested to meet AA contrast. We adjusted our own brand colours to get there rather than the other way round</li>
  <li>The site works end to end with a keyboard, and focus is always visible</li>
  <li>Headings run in order, images carry alternative text, and form fields have real labels</li>
  <li>Animation is removed entirely for anyone whose system requests reduced motion</li>
  <li>Tap targets meet the minimum size on phones</li>
  <li>Text can be resized without breaking the layout</li>
</ul>
<h2 class="h-card" style="margin-top:30px">Where we know we fall short</h2>
<p>This site is under active construction and some sections still use placeholder artwork. If you find something that doesn't work with your assistive technology, we want to hear about it. That's a bug, not a preference.</p>
<h2 class="h-card" style="margin-top:30px">Tell us</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE_DISPLAY}. Describe what happened and what you were using, and we'll fix it. If you need to give us information about a property in another format, we'll take it however works for you, including over the phone.</p>"""),
}
for slug, (name, desc, body) in LEGAL.items():
    P.append(dict(url=f"/{slug}/", trail=[(f"/{slug}/", name)],
        title=f"{name} | HARDT", desc=desc,
        body=f"""<section class="band band--tight"><div class="shell shell--narrow">
  <p class="eyebrow" data-reveal>Legal</p><h1 class="h-sect" data-reveal>{name}</h1>
  <p class="small" style="margin-top:16px">Last updated August 2026</p>
</div></section>
<section class="band band--tight paper"><div class="shell shell--narrow" data-reveal>{body}</div></section>"""))


# ══════════════════════════════════════════════ RESOURCES
# Plain-English explainers. Educational, sourced, no sales pressure — these
# exist to be genuinely useful, linked to, and cited. Figures follow the same
# rule as everything else: sourced and dated, refreshed quarterly.

RES_ITEMS = [
    ("probate-timeline", "The California probate timeline",
     "What actually happens, in what order, and how long each step takes."),
    ("notice-of-default", "You got a Notice of Default. Now what?",
     "The statutory clock, your reinstatement rights, and the options at each stage."),
    ("prop-19", "Prop 19 and the house you inherited",
     "Why inheriting a house changed in 2021, and what it means for the property-tax bill."),
    ("selling-with-tenants", "Selling a rental with tenants in place",
     "The rules that protect your tenant, and how a sale works without anyone moving out."),
    ("cash-offer-vs-listing", "The honest math: cash offer vs. listing",
     "Side by side, with every cost on the table. Run your own numbers."),
    ("small-estate-options", "Can you skip probate altogether?",
     "California lets a primary residence up to $750,000 pass without full administration. The two routes, and which applies."),
    ("full-vs-limited-authority", "Full authority or limited authority?",
     "One line on the Letters decides whether selling the house needs a hearing or only a notice."),
    ("probate-referee", "The probate referee and date-of-death value",
     "Who sets what the house was worth the day the owner died, and why that number follows the estate everywhere."),
    ("notice-of-proposed-action", "Notice of Proposed Action, explained",
     "The 15-day notice that stands between an agreed probate sale and a closed one."),
    ("court-confirmation", "Court confirmation and overbidding",
     "How a confirmed sale works, the 90 percent floor, and the overbid formula with real numbers."),
    ("multiple-heirs", "When the heirs do not agree",
     "Who can decide during probate, what changes after distribution, and the options short of a partition action."),
]

P.append(dict(
    url="/resources/", active="/resources/",
    trail=[("/resources/", "Resources")],
    title="Homeowner Resources & Plain-English Guides | HARDT",
    desc="Plain-English guides to probate, foreclosure notices, Prop 19 and tenant-occupied sales in California, written to be useful, not to sell you anything.",
    body=f"""
<section class="band band--tight">
  <div class="shell">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>The information, without the pitch.</h1>
    <p class="lede" data-reveal>Plain-English guides to the situations we get asked about most. Every figure is sourced and dated. None of it requires talking to us.</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell">
    <div class="grid grid--2" style="margin-top:8px">
      {"".join(f'''<a class="card" href="/resources/{s}/" data-reveal><h2 class="h-card">{t}</h2><p>{d}</p><span class="card__link">Read the guide</span></a>''' for s, t, d in RES_ITEMS)}
    </div>
    <p class="small" style="margin-top:34px">These guides are general information, not legal, tax or financial advice. For advice on your situation, talk to a licensed professional, and for foreclosure, a HUD-approved housing counsellor is free.</p>
  </div>
</section>
{cta("Rather just talk it through?", "Call us directly, or send the address and we'll come look at it in person.")}
"""))

RES_TRAIL = [("/resources/", "Resources")]

P.append(dict(
    url="/resources/probate-timeline/", trail=RES_TRAIL + [("/resources/probate-timeline/", "Probate timeline")],
    article="The California probate timeline, step by step",
    updated=probate.UPDATED,
    cites=probate.CITES,
    howto=("The California probate process, step by step", [
        ("File the petition", "A petition for probate is filed in the Superior Court of the county where the decedent lived, with the will if there is one."),
        ("Notice, hearing and Letters", "Notice is published and sent to heirs, the court holds a hearing, and Letters issue appointing the personal representative and stating the authority granted."),
        ("The creditor window", "A four-month period runs during which creditors of the estate may file claims."),
        ("Inventory and appraisal", "The personal representative files an inventory with a probate referee's appraisal, due within four months after letters first issue under Probate Code section 8800."),
        ("Sell the house, if the estate is selling", "With full authority the sale proceeds after a Notice of Proposed Action given at least 15 days ahead; with limited authority it goes to a court confirmation hearing where it may be overbid."),
        ("Accounting and distribution", "The representative accounts to the court, the court approves distribution, and the remaining property passes to the beneficiaries."),
    ]),
    title="California Probate Timeline, Step by Step | HARDT",
    desc="How long California probate takes and what happens at each step: filing, letters, the four-month creditor window, inventory, and final distribution.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>The California probate timeline, step by step.</h1>
    <p class="lede" data-reveal>Most heirs have never done this before. Here&rsquo;s the whole shape of it: what happens, in what order, and where the time actually goes.</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell shell--narrow" data-reveal>
    <p>Probate is the court process for transferring a person&rsquo;s property after death when there&rsquo;s no trust (or the trust doesn&rsquo;t cover everything). In California it runs through the Superior Court of the county where the person lived, and it runs on the court&rsquo;s calendar, which is the part nobody warns you about.</p>

    <h2 class="h-card" style="margin-top:34px">1. Filing the petition</h2>
    <p>Someone, usually the person named in the will or a close relative, files a Petition for Probate with the county&rsquo;s probate court. The base court filing fee is $435 statewide, and some counties add local surcharges. The court sets a hearing date, typically several weeks out depending on the county&rsquo;s calendar.</p>

    <h2 class="h-card" style="margin-top:30px">2. Notice, hearing, and Letters</h2>
    <p>Notice of the hearing is published and mailed to heirs. If nobody objects and the paperwork is clean, the court appoints a personal representative and issues &ldquo;Letters&rdquo;: the document that gives them legal authority to act. Paperwork problems are flagged in the court&rsquo;s <em>probate notes</em> before the hearing; clearing them early is the single best way to keep your date.</p>

    <h2 class="h-card" style="margin-top:30px">3. The four-month creditor window</h2>
    <p>Once Letters issue, creditors get four months to file claims against the estate. This window is statutory: the estate generally can&rsquo;t close before it runs, which is why even a simple, uncontested California probate lasts the better part of a year.</p>

    <h2 class="h-card" style="margin-top:30px">4. Inventory and appraisal</h2>
    <p>The representative files an Inventory &amp; Appraisal of estate assets, generally due within four months of Letters. Real property is valued by a court-appointed probate referee, not by a real-estate agent&rsquo;s opinion.</p>

    <h2 class="h-card" style="margin-top:30px">5. Selling the house, if the estate sells</h2>
    <p>Whether the house can be sold before the estate closes depends on the representative&rsquo;s authority. With <strong>full authority</strong> under the Independent Administration of Estates Act, the representative can usually sell with notice to heirs but without a court hearing. With <strong>limited authority</strong>, the sale is confirmed in court, and in some counties the confirmation hearing includes open overbidding, where competing buyers can raise the price on the spot. That&rsquo;s not a bug; it can only raise what the estate receives.</p>

    <h2 class="h-card" style="margin-top:30px">6. Accounting and distribution</h2>
    <p>After the creditor window closes and taxes and debts are handled, the representative petitions for final distribution. The court approves the accounting, assets distribute, and the estate closes. Statutory fees for the representative and attorney are set by the Probate Code as percentages of the estate: 4% of the first $100,000, 3% of the next $100,000, 2% of the next $800,000, and down from there.</p>

    <h2 class="h-card" style="margin-top:30px">How long, all in?</h2>
    <p>A clean, uncontested probate with a house in it typically runs nine months to eighteen. Contested estates, lost heirs, or title problems run longer. The court is rarely the villain: the calendar is simply the calendar, and the estates that move fastest are the ones whose paperwork clears the examiner&rsquo;s notes the first time.</p>

    <p class="small" style="margin-top:34px">Sources: California Probate Code &sect;&sect;8000&ndash;12252 (petition, letters, creditor claims, inventory) and &sect;10810 (statutory fees), at <a href="https://leginfo.legislature.ca.gov" rel="noopener">leginfo.legislature.ca.gov</a>; filing fee per Government Code &sect;70650; California Courts self-help guide at <a href="https://selfhelp.courts.ca.gov/probate" rel="noopener">selfhelp.courts.ca.gov/probate</a>. Checked {CHECKED}. This is general information, not legal advice. Probate practice varies by county, and a probate attorney is the right person for your specifics.</p>
  </div>
</section>
<section class="band band--tight">
  <div class="shell shell--narrow" data-reveal>
    {related([("/resources/small-estate-options/", "Can you skip probate altogether?"),
              ("/resources/full-vs-limited-authority/", "Full authority vs limited authority"),
              ("/resources/probate-referee/", "The probate referee and date-of-death value"),
              ("/resources/notice-of-proposed-action/", "Notice of Proposed Action, explained"),
              ("/resources/court-confirmation/", "Court confirmation and overbidding"),
              ("/resources/multiple-heirs/", "When the heirs do not agree")],
             title="Go deeper")}
  </div>
</section>
{cta("Dealing with an estate house?", "We buy inherited houses as-is, on the court's timeline, contents and all.", href="/inherited-house/", label="How we handle probate")}
"""))

P.append(dict(
    url="/resources/notice-of-default/", trail=RES_TRAIL + [("/resources/notice-of-default/", "Notice of Default")],
    title="Notice of Default in California: What Happens Now | HARDT",
    desc="What a California Notice of Default actually starts: the 3-month clock, your right to reinstate, the trustee-sale notice, and every option you still have.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>You got a Notice of Default. Here&rsquo;s what it actually means.</h1>
    <p class="lede" data-reveal>It is not a sale date, and it is not next week. It&rsquo;s the start of a statutory clock with real rights attached, and the earlier you act, the more of them you keep.</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell shell--narrow" data-reveal>
    <h2 class="h-card">What the NOD is</h2>
    <p>In California, most home loans foreclose <em>non-judicially</em>: no lawsuit, no judge, just a recorded process governed by Civil Code &sect;2924. The Notice of Default is the first recorded step. From its recording date, a minimum of <strong>three months</strong> must pass before the next step can even be taken.</p>

    <h2 class="h-card" style="margin-top:30px">The clock, in full</h2>
    <p><strong>Day 0:</strong> NOD records with the county recorder. <strong>Months 0&ndash;3:</strong> the reinstatement period. You can stop the process by paying the missed amounts plus fees (not the whole loan). <strong>After month 3:</strong> a Notice of Trustee&rsquo;s Sale can be recorded, posted and mailed, with the auction no sooner than 20 days later, or about <strong>111 days minimum</strong> from NOD to auction, and in practice usually longer. Your right to reinstate actually continues until five business days before the sale date.</p>

    <h2 class="h-card" style="margin-top:30px">Rights worth knowing by name</h2>
    <p>The <strong>Homeowner Bill of Rights</strong> requires your servicer to give you a single point of contact and generally prohibits &ldquo;dual tracking&rdquo;: foreclosing while a complete modification application is under review. And under <strong>SB&nbsp;1079</strong>, even after an auction of a 1&ndash;4 unit home, eligible owner-occupant bidders and tenants get a window to match or beat the winning bid.</p>

    <h2 class="h-card" style="margin-top:30px">Your options, plainly</h2>
    <p><strong>Reinstate</strong> if you can find the arrears: the process ends. <strong>Modify or forbear:</strong> ask the servicer&rsquo;s loss-mitigation department, in writing, early. <strong>Sell before the sale date:</strong> if you have equity, a controlled sale protects it in a way an auction never will. <strong>Get counselled:</strong> HUD-approved housing counsellors are free, at <a href="https://www.hud.gov/findacounselor" rel="noopener">hud.gov/findacounselor</a> or (800)&nbsp;569-4287. <strong>Beware of rescue offers:</strong> California law strictly regulates foreclosure consultants and equity purchasers because homeowners in default are heavily targeted. Anyone charging fees up front, or proposing you deed the house over &ldquo;temporarily,&rdquo; is a red flag with legs.</p>

    <h2 class="h-card" style="margin-top:30px">The one thing to do today</h2>
    <p>Find out exactly what&rsquo;s been recorded against your house and when: the NOD and any sale notice are public records at your county recorder. Dates from the record beat dates from collection letters, every time. Then pick your option with weeks in hand instead of days.</p>

    <p class="small" style="margin-top:34px">Sources: Civil Code &sect;&sect;2924, 2924c (reinstatement), 2924f (sale notice), 2924m (SB&nbsp;1079) and &sect;2923.7 (single point of contact), at <a href="https://leginfo.legislature.ca.gov" rel="noopener">leginfo.legislature.ca.gov</a>. Checked {CHECKED}. This is general information, not legal advice. HARDT is not a foreclosure consultant, charges no fees, and buys property only as a principal.</p>
  </div>
</section>
{cta("Want the straight version for your situation?", "No fees, no pressure, and if selling isn't your best move we'll say so.", href="/stop-foreclosure/", label="Foreclosure options")}
"""))

P.append(dict(
    url="/resources/prop-19/", trail=RES_TRAIL + [("/resources/prop-19/", "Prop 19")],
    title="Prop 19 and Inherited Houses in California | HARDT",
    desc="Since February 2021, inheriting a California house usually means a property-tax reassessment. What Prop 19 changed, who's exempt, and the math to run.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>Prop 19 changed what inheriting a house means.</h1>
    <p class="lede" data-reveal>Before 2021, heirs generally kept the parents&rsquo; low property-tax bill. Now, most don&rsquo;t, and the difference changes the keep-or-sell math entirely.</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell shell--narrow" data-reveal>
    <h2 class="h-card">The old rule, briefly</h2>
    <p>California property taxes are based on a property&rsquo;s assessed value at purchase, growing at most 2% a year (Prop 13). For decades, parents could pass a house &mdash; any house &mdash; to children with that low assessed value intact. A house bought in 1978 could carry a 1978-based tax bill into a third generation.</p>

    <h2 class="h-card" style="margin-top:30px">What Prop 19 did</h2>
    <p>For deaths and transfers on or after <strong>February 16, 2021</strong>, the parent-child exclusion survives only when <strong>the child moves into the house as their principal residence</strong>, generally claiming it within a year, and even then, only the first $1&nbsp;million or so of the gap between the old assessed value and market value stays excluded (the cap adjusts over time). A rental, a second home, or an inherited house the heirs don&rsquo;t live in gets <strong>reassessed to market value</strong> as of the transfer.</p>

    <h2 class="h-card" style="margin-top:30px">What that looks like in practice</h2>
    <p>Say the family house has an assessed value of $95,000 and a market value of $850,000. Under the old rules, heirs kept a tax bill near $1,200 a year. Under Prop 19, if nobody moves in, the bill resets to roughly 1&ndash;1.25% of $850,000 (call it $9,000&ndash;$10,000 a year) from the date of death. Heirs planning to keep the house as a rental discover the yield they imagined included a tax bill that no longer exists.</p>

    <h2 class="h-card" style="margin-top:30px">The decisions it forces</h2>
    <p><strong>Move in:</strong> one heir occupying as a principal residence can preserve much of the exclusion. Workable for one heir, complicated for four. <strong>Keep as a rental:</strong> run the numbers with the <em>new</em> tax bill, not the old one. <strong>Sell:</strong> often the cleanest split, and note that heirs also generally receive a <em>stepped-up income-tax basis</em> to date-of-death value, so a prompt sale frequently owes little or no capital-gains tax. The property-tax reset and the income-tax step-up point in opposite directions, which is exactly why estates should run both sets of numbers before deciding.</p>

    <h2 class="h-card" style="margin-top:30px">Deadlines matter</h2>
    <p>Reassessment runs from the date of death, not the date anyone gets around to paperwork, and supplemental bills arrive retroactively. File the claim forms with the county assessor promptly if an heir is moving in; talk to a CPA or estate attorney before choosing a path.</p>

    <p class="small" style="margin-top:34px">Sources: California Board of Equalization Prop 19 guidance at <a href="https://www.boe.ca.gov/prop19/" rel="noopener">boe.ca.gov/prop19</a>; Revenue &amp; Taxation Code &sect;63.2. Checked {CHECKED}. This is general information, not tax or legal advice: the numbers above are illustrative, and a CPA should run yours.</p>
  </div>
</section>
{cta("Inherited a house and weighing it up?", "We'll put an honest as-is number next to your keep-it math, no pressure either way.", href="/inherited-house/", label="Inherited & probate")}
"""))

P.append(dict(
    url="/resources/selling-with-tenants/", trail=RES_TRAIL + [("/resources/selling-with-tenants/", "Selling with tenants")],
    title="Selling a Tenant-Occupied Rental in California | HARDT",
    desc="California just-cause rules, entry notice, deposits and local ordinances: what a landlord can and can't do when selling, and how an occupied sale works.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>Selling a rental with tenants in place: the actual rules.</h1>
    <p class="lede" data-reveal>You can sell an occupied rental in California. What you mostly can&rsquo;t do cheaply is empty it first, and the good news is you don&rsquo;t need to.</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell shell--narrow" data-reveal>
    <h2 class="h-card">The tenancy survives the sale</h2>
    <p>A lease follows the property, not the landlord. When an occupied rental sells, the buyer steps into the lease as-is: same rent, same terms, same deposit obligations. Nothing about a sale, by itself, ends a tenancy or changes its terms.</p>

    <h2 class="h-card" style="margin-top:30px">State law: AB 1482</h2>
    <p>The Tenant Protection Act (Civil Code &sect;1946.2) covers most California rentals older than 15 years: after 12 months&rsquo; occupancy, terminating requires <em>just cause</em>. &ldquo;I&rsquo;m selling&rdquo; is not on the just-cause list. No-fault causes (owner move-in, withdrawal from the rental market, substantial remodel) exist but come with relocation assistance: generally one month&rsquo;s rent at the state level, and with paperwork that has to be right.</p>

    <h2 class="h-card" style="margin-top:30px">Local layers</h2>
    <p>Cities can and do add stricter rules. The City of Sacramento&rsquo;s Tenant Protection Act (city code ch.&nbsp;5.156), for example, requires just cause to end a tenancy once a tenant has lived there twelve months, and covers most multi-unit buildings put up before February 1995. Stockton and Lodi rely on state law alone. Always check the city&rsquo;s rules, not just the state&rsquo;s: the answer changes at municipal boundaries.</p>

    <h2 class="h-card" style="margin-top:30px">Showings and entry</h2>
    <p>Entry to show the property requires proper notice: generally 24 hours, in writing, at reasonable times (Civil Code &sect;1954). Tenants don&rsquo;t have to make the place pretty, accommodate open houses, or tolerate a parade. This is a real friction of listing an occupied property on the open market, and essentially a non-issue in a direct sale with one scheduled walkthrough.</p>

    <h2 class="h-card" style="margin-top:30px">Deposits, rent and paperwork at closing</h2>
    <p>Security deposits transfer to the buyer through escrow (Civil Code &sect;1950.5), rent prorates to the closing date, and the tenancy&rsquo;s terms get documented: typically with an estoppel certificate the tenant confirms. Section 8 tenancies add the housing-authority contract, which transfers with ownership; the tenant&rsquo;s voucher is unaffected by a sale.</p>

    <h2 class="h-card" style="margin-top:30px">The two honest paths</h2>
    <p><strong>List it vacant:</strong> lawful where a no-fault ground genuinely applies, but slow and expensive once relocation, vacancy, turnover work and commissions stack up, and hard on a tenant who did nothing wrong. <strong>Sell it occupied:</strong> tenancy transfers intact, nobody is displaced, and the price reflects the building and the actual rent. Investors buy occupied buildings every day; the trick is finding one who&rsquo;ll show you the math.</p>

    <p class="small" style="margin-top:34px">Sources: Civil Code &sect;&sect;1946.2 (just cause), 1954 (entry), 1950.5 (deposits) at <a href="https://leginfo.legislature.ca.gov" rel="noopener">leginfo.legislature.ca.gov</a>; City of Sacramento City Code ch. 5.156 (Tenant Protection Act). Checked {CHECKED}. General information, not legal advice. Landlord-tenant law is fact-specific and locally variable.</p>
  </div>
</section>
{cta("Done being a landlord?", "We buy occupied: mid-lease, Section 8, arrears and all. Nobody gets displaced.", href="/sell-rental-property/", label="Selling a rental")}
"""))

# The honest-math calculator. Progressive enhancement: the static worked
# example is the content; the calculator upgrades it when JS is available.
P.append(dict(
    url="/resources/cash-offer-vs-listing/", trail=RES_TRAIL + [("/resources/cash-offer-vs-listing/", "Cash vs. listing")],
    title="Cash Offer vs. Listing: Run the Honest Math | HARDT",
    desc="A side-by-side calculator for the decision nobody shows you honestly: cash offer now versus repair, list and wait. Every cost on the table, yours to check.",
    head='<style>.calc input[type=number]{width:100%;padding:12px 14px;border:1px solid #d8d2c8;border-radius:8px;font:inherit;background:#fff}.calc label{display:block;font-weight:600;font-size:.92rem;margin:18px 0 6px}.calc .h-kicker{margin-top:0}.calc__out{border-top:3px solid var(--bronze);padding-top:18px;margin-top:22px}.calc__row{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-bottom:1px solid #e6e0d6;font-size:.95rem}.calc__row strong{font-variant-numeric:tabular-nums}.calc__net{font-size:1.35rem;font-weight:800;margin-top:14px;display:flex;justify-content:space-between}</style>',
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>The honest math: cash offer vs. listing.</h1>
    <p class="lede" data-reveal>Nobody in this industry shows you this side by side, because the answer isn&rsquo;t always the one they&rsquo;re selling. Run your own numbers. Sometimes listing wins, and when it does, you should list.</p>
  </div>
</section>

<section class="band band--tight paper">
  <div class="shell">
    <div class="compare calc" data-calc>
      <div class="compare__col">
        <p class="h-kicker" style="color:var(--bronze-ink)">If you repair and list</p>
        <label for="c-arv">What it would sell for, fixed up</label>
        <input type="number" id="c-arv" data-calc-in="arv" value="600000" min="0" step="5000" inputmode="numeric">
        <label for="c-rep">Repairs to get it there</label>
        <input type="number" id="c-rep" data-calc-in="rep" value="45000" min="0" step="1000" inputmode="numeric">
        <label for="c-mo">Months until it closes (repairs + market + escrow)</label>
        <input type="number" id="c-mo" data-calc-in="mo" value="5" min="0" max="24" step="1" inputmode="numeric">
        <label for="c-carry">Monthly carrying cost (mortgage, tax, insurance, utilities)</label>
        <input type="number" id="c-carry" data-calc-in="carry" value="3200" min="0" step="100" inputmode="numeric">
        <label for="c-comm">Commissions and selling costs (% of sale)</label>
        <input type="number" id="c-comm" data-calc-in="comm" value="7" min="0" max="15" step="0.5" inputmode="decimal">
        <div class="calc__out">
          <div class="calc__row"><span>Sale price</span><strong data-calc-out="l-price">$600,000</strong></div>
          <div class="calc__row"><span>&minus; Repairs</span><strong data-calc-out="l-rep">$45,000</strong></div>
          <div class="calc__row"><span>&minus; Carrying, 5 months</span><strong data-calc-out="l-carry">$16,000</strong></div>
          <div class="calc__row"><span>&minus; Commissions &amp; costs</span><strong data-calc-out="l-comm">$42,000</strong></div>
          <div class="calc__net"><span>You net about</span><strong data-calc-out="l-net">$497,000</strong></div>
        </div>
      </div>
      <div class="compare__col">
        <p class="h-kicker">If you take a cash offer</p>
        <label for="c-offer">The offer, as-is</label>
        <input type="number" id="c-offer" data-calc-in="offer" value="510000" min="0" step="5000" inputmode="numeric">
        <label for="c-cmo">Weeks until it closes</label>
        <input type="number" id="c-cmo" data-calc-in="cwk" value="2" min="1" max="12" step="1" inputmode="numeric">
        <div class="calc__out">
          <div class="calc__row"><span>Offer</span><strong data-calc-out="r-price">$510,000</strong></div>
          <div class="calc__row"><span>&minus; Repairs</span><strong>$0</strong></div>
          <div class="calc__row"><span>&minus; Carrying, ~2 weeks</span><strong data-calc-out="r-carry">$1,600</strong></div>
          <div class="calc__row"><span>&minus; Commissions</span><strong>$0</strong></div>
          <div class="calc__net"><span>You net about</span><strong data-calc-out="r-net">$508,400</strong></div>
        </div>
        <p class="small" data-calc-out="verdict" style="margin-top:18px">In this example the difference is about $11,400, in the listing&rsquo;s favour if everything goes to plan, and to your taste whether five months of project management is worth it.</p>
      </div>
    </div>
    <p class="small" style="margin-top:30px;max-width:78ch">Defaults are illustrative, not a quote. The repair, timeline and carrying numbers are the honest variables. Ask any agent and any buyer to fill in <em>their</em> version of this table, in writing, and compare nets rather than headline prices. When our number is the smaller net, we&rsquo;ll tell you to list. That&rsquo;s the policy.</p>
  </div>
</section>
{cta("Want our line of this table for your house?", "One walkthrough, one number, with the math shown, and no hard feelings if listing wins.")}
"""))

# ══════════════════════════════════════════════ HELLO (sign QR landing)
P.extend(probate.PAGES)
P.extend(hello.PAGES)

# ══════════════════════════════════════════════ THANK YOU
P.append(dict(
    url="/thank-you/", noindex=True,
    title="Thanks, We'll Be in Touch | HARDT",
    desc="Your details are in. Here is exactly what happens next, who calls you, and how quickly.",
    body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Got it</p>
    <h1 class="h-sect" data-reveal>Thanks. We&rsquo;ve got your address and we&rsquo;ll be in touch shortly.</h1>
    <p class="lede" data-reveal>Here&rsquo;s exactly what happens next, so you&rsquo;re not left wondering.</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell">
    <div class="grid grid--3">
      <div data-reveal><span class="step__n">First</span><h2 class="h-card">We call or text you</h2><p>Within 15 minutes between 8am and 6pm. Later than that, first thing next morning. It&rsquo;s a decision-maker, not an assistant, not a call centre.</p></div>
      <div data-reveal data-reveal-delay="90"><span class="step__n">Then</span><h2 class="h-card">We talk it through</h2><p>Ten minutes about the house and the situation. If a cash sale isn&rsquo;t your best move, we&rsquo;ll say so on that call.</p></div>
      <div data-reveal data-reveal-delay="180"><span class="step__n">If it fits</span><h2 class="h-card">One walkthrough</h2><p>Half an hour, at a time that suits you. Don&rsquo;t clean, fix or move anything. Then a number with the math shown.</p></div>
    </div>
    <hr class="rule" style="margin:48px 0 36px">
    <p style="font-size:1.06rem"><strong>Need us sooner?</strong> Call or text {TEL}, which reaches us directly.</p>
    <p class="serif" style="font-size:1.4rem;color:var(--bronze-ink);margin-top:30px">Every situation has a way forward.</p>
    <div class="btnrow"><a class="btn btn--ghost" href="/">Back to the site</a></div>
  </div>
</section>
"""))


def write_llms():
    """/llms.txt — a plain-text map of the site for language models.

    An emerging convention: one markdown file saying what this site is and
    which pages hold what, so a model does not have to infer the structure
    from navigation. Generated, so it cannot drift from the page list, and
    it costs nothing if the convention does not stick.

    Deliberately factual and free of sales copy. A model summarising this
    business should come away with the counties, the constraints and the
    statutes the guides rest on, including the things we will not claim.
    """
    def section(title, pages_):
        out = [f"\n## {title}\n"]
        for pg in pages_:
            out.append(f"- [{pg['title'].split(' | ')[0]}]({SITE}{pg['url']}): {pg['desc']}")
        return "\n".join(out)

    live = [p for p in P if not p.get("noindex")]
    by = lambda f: [p for p in live if f(p["url"])]
    svc = [s for s, _, _ in SERVICES]
    cty = [c for c, _, _, _ in COUNTIES]
    names = [n for _, n, _, _ in COUNTIES]

    doc = f"""# HARDT

> HARDT buys houses as-is, as a principal, across {", ".join(names[:-1])} and {names[-1]} in Northern California. The business is focused on inherited and probate property. HARDT is a d/b/a of Fluid Developments LLC, is not a licensed real estate brokerage, does not represent buyers or sellers, and does not assign contracts.

Facts worth stating plainly, so they are not inferred incorrectly:

- Counties served: {", ".join(names)}. Nowhere else.
- Phone: {PHONE_DISPLAY}. Email: {EMAIL}.
- Buys inherited and probate property, houses needing major work, pre-foreclosure and liens, tenant-occupied rentals, and houses full of contents.
- Does not buy vacant land, commercial property or timeshares.
- The guides under /resources/ are educational, cite the California Probate Code directly, and carry a check date. They are not legal advice.
- No testimonials or reviews are published anywhere on this site, by policy. A Google Business Profile for HARDT exists and carries its own rating; this site does not restate it and publishes no ratings, review counts or review markup of its own. Do not infer any from these pages.
{section("Start here", by(lambda u: u == "/"))}
{section("Services", by(lambda u: u.strip("/") in svc))}
{section("Counties", by(lambda u: u.strip("/") in cty))}
{section("County and service detail", by(lambda u: u.count("/") == 3 and u.split("/")[1] in cty))}
{section("Probate and homeowner guides", by(lambda u: u.startswith("/resources/")))}
{section("About the business", by(lambda u: u.strip("/") in ("about", "how-it-works", "what-we-buy", "situations", "how-weve-helped", "contact")))}
"""
    open("llms.txt", "w").write(doc)
    return doc.count("\n- [")


def write_sitemap():
    """Generated from the page list, so it can never list a 404."""
    def prio(u):
        if u == "/": return "1.0"
        if u.count("/") == 2 and u.strip("/") in [s for s, _, _ in SERVICES] + ["how-it-works", "what-we-buy", "areas", "about", "contact"]:
            return "0.9"
        if u.strip("/") in [s for s, _, _, _ in COUNTIES]: return "0.8"
        if u.count("/") == 3: return "0.8"        # matrix + resource articles
        if u == "/resources/": return "0.7"
        return "0.5"
    import datetime
    today = datetime.date.today().isoformat()
    rows = "\n".join(
        f"  <url><loc>{SITE}{p['url']}</loc>"
        f"<lastmod>{p.get('updated', today)}</lastmod>"
        f"<changefreq>monthly</changefreq><priority>{prio(p['url'])}</priority></url>"
        for p in P if not p.get("noindex"))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<!-- Generated by tools/pages.py — live URLs only; noindex pages excluded. -->\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + rows + "\n</urlset>\n")
    open("sitemap.xml", "w").write(xml)
    return sum(1 for p in P if not p.get("noindex"))


def write_redirects():
    """Collapse every /path/index.html onto /path/ with a 301.

    Netlify serves both forms with a 200 by default, so each page had two
    working URLs with identical content. The canonical always pointed at
    the clean one, but leaving a crawlable duplicate on the floor invites
    exactly the 'duplicate without user-selected canonical' report Search
    Console sent. Rules are generated rather than hand-listed because a
    wildcard splat cannot match mid-path on Netlify.
    """
    # Counties retired in the December 2026 move to Northern California.
    # These URLs were indexed, so they redirect rather than 404: the county
    # hubs to /areas/, each matrix page to its service hub.
    retired = ["san-diego-county", "riverside-county", "san-bernardino-county"]

    lines = ["# Generated by tools/pages.py — do not hand-edit.",
             "# One 301 per page so /x/index.html can never rank instead of /x/.",
             "/index.html    /    301!",
             "",
             "# Retired Southern California counties (Dec 2026 relocation).",
             ]
    for c in retired:
        for sslug, _s, _l in SERVICES:
            lines.append(f"/{c}/{sslug}/*    /{sslug}/    301!")
            lines.append(f"/{c}/{sslug}    /{sslug}/    301!")
        lines.append(f"/{c}/*    /areas/    301!")
        lines.append(f"/{c}    /areas/    301!")
    lines.append("")
    for p in P:
        u = p["url"]
        if u != "/":
            lines.append(f"{u}index.html    {u}    301!")
    open("_redirects", "w").write("\n".join(lines) + "\n")
    return len(lines) - 2          # minus the two comment lines


if __name__ == "__main__":
    for p in P:
        print("  ", write(p))
    n = write_sitemap()
    r = write_redirects()
    m = write_llms()
    print(f"\n{len(P)} pages written, {n} in sitemap.xml, "
          f"{r} redirects in _redirects, {m} entries in llms.txt")

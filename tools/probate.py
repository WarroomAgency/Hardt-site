"""The probate explainer cluster.

Six guides aimed at the questions an executor actually types into a search
box, built on top of the California Probate Code rather than on the summaries
that circulate about it. Every figure here was read from leginfo in December
2026 and carries its section number, because the ones that circulate are
frequently wrong in specific, checkable ways:

  * The small-estate affidavit is quoted as $166,250 (the figure printed in
    §13100) or $208,850 (the figure actually in force). Both appear online as
    bare numbers with no date. The statute says $166,250 "as adjusted
    periodically in accordance with Section 890", and §890 hands the
    adjustment to the Judicial Council on a three-year cycle.
  * The $750,000 primary-residence threshold is routinely reported as the
    affidavit limit. It is not. It belongs to a separate petition, §13151,
    and §13100 explicitly excludes property covered by it.
  * §890(d) is the part nobody mentions: the threshold that applies is the
    one in force at the date of DEATH, not the date you file.

These pages exist to be useful and to be cited. They are educational: they
state options and name the professional you need. They never give legal
advice, and they never pretend a sale to us is the answer to a legal
question. Keep it that way.
"""
from build import answer, keyfacts, table, related, cta, faq_block

CHECKED = "December 2026"
UPDATED = "2026-12-20"

L = "https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PROB&sectionNum="


def _sec(n):
    return f'<a href="{L}{n}" rel="noopener">&sect;{n}</a>'


DISCLAIM = (
    '<p class="small" style="margin-top:34px">General information, not legal '
    'advice. Probate is fact-specific and the right route depends on how title '
    'was held, what the will says and who survives. A probate attorney will '
    'answer this for your estate in one conversation, and most will tell you '
    'quickly if you do not need them. Figures checked '
    f'{CHECKED}; the dollar thresholds adjust and we re-verify quarterly.</p>')

# Shared source list. Everything in the cluster traces back to these.
CITES = [
    ("California Probate Code §13100", L + "13100"),
    ("California Probate Code §13151", L + "13151"),
    ("California Probate Code §890", L + "890"),
    ("California Probate Code §10311", L + "10311"),
    ("California Probate Code §10503", L + "10503"),
    ("California Probate Code §10586", L + "10586"),
    ("California Probate Code §8800", L + "8800"),
]

# Cross-links. Each page points at the three most useful siblings rather
# than dumping the whole cluster at the bottom of every page.
R = {
    "small-estate-options":     "Can you skip probate altogether?",
    "full-vs-limited-authority": "Full authority vs limited authority",
    "probate-referee":          "The probate referee and date-of-death value",
    "notice-of-proposed-action": "Notice of Proposed Action, explained",
    "court-confirmation":       "Court confirmation and overbidding",
    "multiple-heirs":           "When the heirs do not agree",
    "probate-timeline":         "The California probate timeline",
    "prop-19":                  "Prop 19 and the house you inherited",
}


def _rel(*slugs):
    return related([(f"/resources/{s}/", R[s]) for s in slugs])


def _page(slug, crumb, title, desc, h1, lede, body, **kw):
    d = dict(
        url=f"/resources/{slug}/",
        trail=[("/resources/", "Resources"), (f"/resources/{slug}/", crumb)],
        title=title, desc=desc, article=h1, updated=UPDATED, cites=CITES,
        body=f"""
<section class="band band--tight">
  <div class="shell shell--narrow">
    <p class="eyebrow" data-reveal>Resources</p>
    <h1 class="h-sect" data-reveal>{h1}</h1>
    <p class="lede" data-reveal>{lede}</p>
  </div>
</section>
<section class="band band--tight paper">
  <div class="shell shell--narrow" data-reveal>
{body}
{DISCLAIM}
  </div>
</section>
{cta("Want to talk it through with a person?", "No fee, nothing to sign, and we will tell you if you do not need us.")}
""")
    d.update(kw)
    return d


PAGES = []

# ════════════════════════════════════════════════════════════════════
# 1. The one most people have never heard of, and the most valuable.
# ════════════════════════════════════════════════════════════════════
PAGES.append(_page(
    "small-estate-options", "Skipping probate",
    "Can You Avoid Probate in California? The $750,000 Rule | HARDT",
    "California lets a primary residence worth up to $750,000 pass by court petition without full probate. The thresholds, and the date that decides which applies.",
    "Can you skip probate altogether?",
    "Quite often, yes. California has two shortcuts, and one of them was rewritten in 2025 to cover most ordinary houses.",
    f"""
    {answer("California offers two routes that avoid full probate administration. "
            "A small-estate affidavit under " + _sec(13100) + " covers estates under the "
            "adjusted threshold, and a petition under " + _sec(13151) + " can transfer a "
            "decedent&rsquo;s primary residence worth up to $750,000. Both require 40 days to "
            "have passed since the death.")}

    <p>For years the honest answer to &ldquo;can we avoid probate?&rdquo; in California was
    usually no, because the small-estate threshold sat far below the price of
    any house. That changed. A separate procedure now exists specifically for
    a decedent&rsquo;s home, and in Sacramento, San Joaquin, Fresno and Kern counties a
    large share of estate houses fall underneath its ceiling.</p>

    {keyfacts([
        ("Primary residence petition", f"Up to $750,000 gross value, under {_sec(13151)}"),
        ("Small-estate affidavit", f"$166,250 as written in {_sec(13100)}, adjusted to $208,850 for deaths on or after 1 April 2025"),
        ("Waiting period", "40 days from the date of death, for both routes"),
        ("How the limits move", f"Judicial Council adjusts every three years by CPI, rounded to $25 ({_sec(890)})"),
        ("Which limit applies", "The one in force on the date of death, not the date you file"),
    ])}

    <h2>The $750,000 primary residence petition</h2>
    {answer("If the decedent left real property that was their primary residence in "
            "California, and its gross value does not exceed $750,000, a successor can "
            "petition the court for an order determining succession to it rather than "
            "opening a full probate. Forty days must have passed since the death.")}

    <p>That is the plain reading of {_sec(13151)}. The important words are
    <em>primary residence</em> and <em>gross value</em>. A rental the decedent
    owned does not qualify. And gross value means the value of the property,
    not the equity in it: a house worth $700,000 with a $400,000 mortgage is a
    $700,000 house for this purpose, not a $300,000 one. That catches people
    out, and it catches them out in the direction of thinking they qualify
    when they do not.</p>

    <p>This is a court petition, not a form you hand to a bank. It still
    involves a filing, a hearing and an order. What it avoids is the full
    administration: no personal representative appointed over months, no
    inventory of the whole estate, no creditor-claim period running its
    course, no final accounting. For an ordinary house and a family who agree
    with each other, that is the difference between a matter of months and a
    matter of a year or more.</p>

    <h2>The small-estate affidavit, and why two numbers circulate</h2>
    {answer("Both $166,250 and $208,850 are quoted as the California small-estate limit, "
            "and both are defensible. The statute prints $166,250. The Judicial Council "
            "adjusts it on a three-year cycle, and the adjusted figure for deaths on or "
            "after 1 April 2025 is $208,850.")}

    <p>{_sec(13100)} lets a successor collect estate property by sworn affidavit,
    without letters of administration, if the gross value of the decedent&rsquo;s
    real and personal property in California is under the limit and 40 days
    have passed. The statute itself says $166,250 &ldquo;as adjusted periodically in
    accordance with Section 890&rdquo;. {_sec(890)} then hands the job to the Judicial
    Council: every three years from 1 April 2022, adjusted by the Consumer
    Price Index and rounded to the nearest $25, with the next adjustment due
    1 April 2028.</p>

    <p>So a page quoting $166,250 is reading the code, and a page quoting
    $208,850 is reading the current list. Neither is lying. The reason to care
    is that a bare number with no date attached cannot tell you which estate
    it applies to.</p>

    {table("Which threshold applies to your estate",
           ["Date of death", "Small-estate affidavit limit"],
           [["1 April 2022 to 31 March 2025", "$184,500"],
            ["On or after 1 April 2025", "$208,850"],
            ["Next scheduled adjustment", "1 April 2028"]])}

    <h2>The detail almost nobody mentions</h2>
    {answer("The threshold is fixed by the date of death, not the date you file. "
            "Probate Code &sect;890(d) says an adjustment does not apply where the "
            "decedent&rsquo;s death preceded the adjustment date. An estate from 2024 is "
            "measured against the 2022 figure however long you wait.")}

    <p>This cuts both ways and it is worth knowing before anyone gets their
    hopes up. Waiting does not lift an estate over a threshold, and a death
    shortly before an adjustment date does not get the benefit of the new
    number. If an estate sits slightly above the line, the answer is a
    different procedure, not a delay.</p>

    <h2>And if neither route fits</h2>
    <p>Then it is a full probate, and the rest of this section covers what that
    actually looks like: who gets authority to sell and how much of it, how the
    house gets valued, and whether a sale needs the court&rsquo;s sign-off or only a
    notice to the heirs. None of it is as bad as the word &ldquo;probate&rdquo; sounds, and
    a house can usually be sold long before the estate closes.</p>

    <p>What we do in the meantime is straightforward. We buy the house as it
    is, contents included, and we work to whatever timeline the estate&rsquo;s
    lawyer sets rather than asking the estate to work to ours. If one of the
    shortcuts above turns out to apply, the sale gets simpler and faster, and
    that is good for you whether or not we are the buyer.</p>

    {_rel("full-vs-limited-authority", "probate-timeline", "prop-19")}
""",
    faq=[
        ("Does the $750,000 limit count the mortgage?",
         "<p>No. It is gross value, not equity. A house worth $700,000 with $400,000 still owed is a $700,000 house for this test. That is the most common reason a family thinks they qualify and then finds they do not.</p>"),
        ("Can I use the affidavit for the house itself?",
         "<p>Section 13100 counts real and personal property, but it expressly excludes property included in a §13151 petition. In practice the house usually goes through §13151 or a full probate, and the affidavit handles bank accounts and personal property. Your attorney will route it.</p>"),
        ("Does avoiding probate change the property tax reassessment?",
         "<p>No. Reassessment is a Prop 19 question and runs on its own rules regardless of which transfer route you use. The two are decided separately, and the Prop 19 answer is usually the one with more money attached.</p>"),
    ]))

# ════════════════════════════════════════════════════════════════════
# 2. Full vs limited authority — decides whether a sale needs the court.
# ════════════════════════════════════════════════════════════════════
PAGES.append(_page(
    "full-vs-limited-authority", "Full vs limited authority",
    "Full vs Limited Authority in California Probate | HARDT",
    "Whether an executor can sell the house without a court hearing comes down to one line on the Letters. What each authority means, and how to tell which you have.",
    "Full authority or limited authority?",
    "One line on a single court document decides whether selling the house needs a hearing or only a notice. It is the first thing to check.",
    f"""
    {answer("Under the Independent Administration of Estates Act, a personal representative "
            "granted <strong>full authority</strong> can sell estate real property without a court "
            "confirmation hearing, after giving a Notice of Proposed Action. With "
            "<strong>limited authority</strong>, selling real property still requires the court to "
            "confirm the sale.")}

    <p>When the court appoints someone to administer an estate it issues a
    document called Letters. On it, the authority granted is stated. That line
    governs more of the sale than anything else in the file, and plenty of
    families get well into a transaction without anyone having read it.</p>

    {keyfacts([
        ("Where to look", "The Letters issued by the court, not the petition you filed"),
        ("Full authority", "Real property can be sold without court confirmation, with notice to the heirs"),
        ("Limited authority", "Real property sales go to the court for confirmation"),
        ("Notice required", f"Not less than 15 days before the action ({_sec(10586)})"),
        ("Always needs the court", f"Compensation, accounts, distribution and any self-dealing ({_sec(10501)})"),
    ])}

    <h2>What full authority actually lets you do</h2>
    {answer("Sell the house on ordinary terms, at a price you judge reasonable, without a "
            "hearing and without the 90 percent-of-appraisal floor that governs confirmed "
            "sales. You give the heirs a Notice of Proposed Action at least 15 days ahead, "
            "and if nobody objects, the sale proceeds.")}

    <p>This is the route most California estates take, and it is the reason a
    probate sale can move at something close to a normal pace. It does not mean
    the representative answers to nobody: the heirs get told what is proposed
    and have a genuine right to object, and the representative still owes the
    estate a duty to get a fair price. It means the court is not scheduling it.</p>

    <h2>What limited authority does not let you do</h2>
    {answer("Sell, exchange, or grant an option on estate real property, or borrow against "
            "it, without the court. Everything else in ordinary administration is still "
            "available. Limited authority is a restriction aimed squarely at real "
            "property.")}

    <p>If this is the estate you are in, the sale runs through court
    confirmation: a petition, a hearing, a price that must come in at or above
    90 percent of the probate referee&rsquo;s appraisal, and the possibility of
    somebody showing up to overbid on the day. None of that is a disaster. It is
    a different and slower shape, and it needs to be planned for rather than
    discovered.</p>

    <h2>Things the court supervises either way</h2>
    <p>{_sec(10501)} lists the actions that need court supervision whatever
    authority was granted. They are mostly the ones where the representative
    might be tempted: their own compensation, their attorney&rsquo;s compensation,
    settlement of accounts, preliminary and final distribution, and any sale or
    exchange of estate property <em>to</em> the representative or their
    attorney. Selling the house to an unrelated buyer is not on that list. Selling
    it to yourself very much is.</p>

    <h2>How this changes what we do</h2>
    <p>Practically, not much on our side, which is the point of saying so. With
    full authority we work to the notice period. With limited authority we are
    willing to be the accepted offer that goes to confirmation and to stand
    through an overbid, and we will tell you plainly that the process can take
    the house away from us on the day. Either way we are not asking the estate
    to make repairs, empty the house or hold open days while the paperwork
    runs.</p>

    <h2>The two routes side by side</h2>

    {table("What changes with the authority granted",
           ["", "Full authority", "Limited authority"],
           [["Court hearing to sell", "Not required", "Required"],
            ["Notice to heirs", "15 days before", "Plus the confirmation hearing"],
            ["Minimum price", "No statutory floor", "At least 90% of appraisal"],
            ["Open to overbid", "No", "Yes, at the hearing"],
            ["Commission approval", "Negotiated", "Approved by the court"],
            ["Typical added time", "About two to three weeks", "Often two months or more"]])}

    <h2>What happens if the authority was not there</h2>
    {answer("A sale made without the authority it required is not a technicality the "
            "escrow will catch for you. It can be challenged afterwards by a beneficiary, "
            "and title insurers look closely at probate chains precisely because of "
            "it.")}

    <p>This is the reason we read the Letters before we write an offer rather
    than after, and why a competent title officer will ask for them early. An
    estate that sells on full-authority assumptions when the Letters say limited
    has a problem that surfaces at the worst possible moment, usually when the
    buyer&rsquo;s title company declines to insure. Nobody is served by discovering
    it late.</p>

    {_rel("notice-of-proposed-action", "court-confirmation", "probate-referee")}
""",
    faq=[
        ("How do I find out which authority I have?",
         "<p>Read the Letters the court issued. The authority granted is stated on the face of them. If you are not sure what you are looking at, the estate's attorney can tell you in a sentence, and so can the probate clerk, though the clerk cannot advise you on what it means.</p>"),
        ("Can limited authority be upgraded to full?",
         "<p>A representative can petition the court for full authority. Whether it is granted depends on the circumstances and on whether any interested person objects. It is worth asking the attorney early, because getting it changes the shape of the whole sale.</p>"),
        ("If I have full authority, can an heir still stop the sale?",
         "<p>They can object to the Notice of Proposed Action, which pushes the matter in front of the judge rather than ending it. That is why the notice exists. An objection is not a veto, but it is a real brake, and it is far better to find the disagreement at the notice stage than at closing.</p>"),
    ]))

# ════════════════════════════════════════════════════════════════════
# 3. The probate referee.
# ════════════════════════════════════════════════════════════════════
PAGES.append(_page(
    "probate-referee", "The probate referee",
    "The Probate Referee and Date-of-Death Value | HARDT",
    "Who the probate referee is, why the court appoints one to value an inherited house, and what the date-of-death appraisal does to the sale price and the tax basis.",
    "The probate referee and date&#8209;of&#8209;death value",
    "A court-appointed appraiser sets what the house was worth the day the owner died. That number follows the estate everywhere.",
    f"""
    {answer("A probate referee is appointed by the court to appraise the estate&rsquo;s "
            "non-cash assets, the house included, as of the date of death. That figure "
            "goes on the Inventory and Appraisal, sets the floor for a court-confirmed "
            "sale, and is normally the stepped-up tax basis the heirs inherit.")}

    <p>Executors are often surprised that they do not simply get to pick an
    appraiser, or use the estate agent&rsquo;s opinion of value. In a full California
    probate the court assigns a referee, and that person&rsquo;s number is the one the
    file runs on.</p>

    {keyfacts([
        ("Who appoints them", "The court, from a panel, rather than the family"),
        ("What they value", "The estate&rsquo;s non-cash assets, including real property"),
        ("As of when", "The date of death, not today"),
        ("Why it matters to a sale", f"A court-confirmed sale must reach at least 90% of the appraised value ({_sec(10503)})"),
        ("Why it matters afterwards", "It is normally the stepped-up basis for capital gains"),
    ])}

    <h2>Date of death, not today</h2>
    {answer("The referee values the property as it stood on the day the owner died. In a "
            "rising market an estate that takes a year to administer can find the "
            "appraisal sitting below what the house would fetch now. In a falling one, "
            "above it.")}

    <p>This is the single most common source of confusion we hear. An heir sees
    an appraisal of $380,000, gets an offer near that, and assumes somebody is
    taking advantage, because a neighbour&rsquo;s house just listed at $450,000. The
    appraisal is not a current valuation and was never meant to be. It is a
    snapshot of a date that has passed, and in a court-confirmed sale it is the
    floor the price has to clear, not the ceiling it has to stop at.</p>

    <h2>The 90 percent floor</h2>
    {answer("Where a sale goes through court confirmation, it must come in at no less than "
            "90 percent of the appraised value. An offer below that cannot be confirmed, "
            "however reasonable it looks to the family.")}

    <p>{_sec(10503)} sets this out among the requirements that attach to
    confirmed sales. It is a protection against an estate being sold off
    cheaply, and it does its job. It also means that if a house has deteriorated
    badly since the date of death, or if the appraisal was simply high, a sale
    can be genuinely difficult to get confirmed and the estate may need to go
    back to the court about it. That is a conversation for the attorney, and it
    is better had early.</p>

    <h2>The part that is worth real money later</h2>
    {answer("The date-of-death value usually becomes the heirs&rsquo; cost basis for capital "
            "gains. Sell near that figure soon after death and the taxable gain is "
            "typically small, regardless of what the parents originally paid.")}

    <p>This is the reason an inherited house and a house you have owned for
    thirty years are completely different tax propositions, and it is why we
    will not pretend to advise on it. A house bought in 1974 for $31,000 and
    appraised at $420,000 on the date of death does not carry a gain on
    $389,000 for the heirs. Ask a CPA what your number is before you decide
    anything, because the answer is often far better than people fear and it
    changes what the right move is.</p>

    <p>What we do with the referee&rsquo;s figure is simple: we read it, we price the
    house on its actual condition today, and we show you both numbers side by
    side so the gap between them is explainable rather than suspicious.</p>

    <h2>When the appraisal has to be done</h2>
    {answer("The inventory and appraisal must be filed within four months after letters "
            "are first issued to the personal representative (" + _sec(8800) + "). The court can "
            "extend that, and partial inventories are allowed, but four months is the "
            "default clock.")}

    <p>This matters for a sale because the referee&rsquo;s number is often the thing
    everyone is waiting on. Until the house is appraised there is no floor for a
    confirmed sale and no settled figure for the estate&rsquo;s accounting. If the
    appraisal is slow and the estate is carrying an empty house through a
    winter, it is worth asking the attorney whether a partial inventory covering
    the real property can be filed ahead of the rest.</p>

    <h2>The house is empty and the clock is running</h2>
    <p>An unoccupied inherited house is an expensive thing to hold. Insurance is
    the one that catches families out: a standard homeowner&rsquo;s policy can lapse
    or be voided on a vacant property, and an estate that discovers this after a
    burst pipe has a much smaller asset than it had before. Tell the insurer the
    house is vacant, in writing, and get whatever vacancy endorsement they
    offer. It costs more. It costs considerably less than the alternative.</p>

    {_rel("court-confirmation", "prop-19", "full-vs-limited-authority")}
""",
    faq=[
        ("Can the family challenge the referee's appraisal?",
         "<p>There is a process for objecting to an appraisal, and an independent appraisal can be put in front of the court. It is not quick and it is not free, so it tends to be worth it only where the number is substantially wrong in a way that changes the outcome. Ask the attorney whether your gap justifies it.</p>"),
        ("Does the referee come and look at the house?",
         "<p>Practice varies. Some inspect, some value from records and comparable sales, particularly where access is difficult. If the house has condition problems that would not show in the records, say so in writing early rather than hoping it is noticed.</p>"),
        ("Who pays the probate referee?",
         "<p>The referee is compensated out of the estate on a statutory basis tied to the value of the assets appraised, plus expenses. It is an estate cost rather than something an heir pays personally, and the attorney will account for it.</p>"),
    ]))

# ════════════════════════════════════════════════════════════════════
# 4. Notice of Proposed Action.
# ════════════════════════════════════════════════════════════════════
PAGES.append(_page(
    "notice-of-proposed-action", "Notice of Proposed Action",
    "Notice of Proposed Action in a Probate Sale | HARDT",
    "What a Notice of Proposed Action is, who has to receive one, the 15-day rule under Probate Code 10586, and what happens if an heir objects to the sale.",
    "Notice of Proposed Action, explained",
    "With full authority, this short notice is what stands between an agreed sale and a closed one.",
    f"""
    {answer("A Notice of Proposed Action tells the heirs and devisees what the personal "
            "representative intends to do before it is done. For a sale it must be "
            "delivered not less than 15 days beforehand under " + _sec(10586) + ". If nobody "
            "objects, the action proceeds without a court hearing.")}

    <p>It is a modest document that does a lot of work. Under independent
    administration the court steps back, and the notice is what replaces its
    supervision: the people with a stake in the estate get told, in advance, and
    get a real opportunity to say no.</p>

    {keyfacts([
        ("Minimum notice", f"15 days before the date the action may be taken ({_sec(10586)})"),
        ("Who receives it", f"Affected devisees and heirs, anyone who filed for special notice, and the Attorney General where the estate may escheat ({_sec(10581)})"),
        ("How it is delivered", "Under the service rules, by mail to the last known address or otherwise as permitted"),
        ("If nobody objects", "The representative may proceed, with no hearing"),
        ("If someone objects", "The matter goes to the court rather than simply stopping"),
    ])}

    <h2>Who has to be told</h2>
    {answer("Each known devisee and each known heir whose interest would be affected, "
            "anyone who has filed a request for special notice, and the Attorney General "
            "if part of the estate would escheat to the state.")}

    <p>{_sec(10581)} sets the list out. The phrase that matters is
    <em>whose interest in the estate would be affected</em>. A beneficiary
    receiving a fixed cash gift that the sale does not touch is in a different
    position from the children splitting the residue. If there is any doubt
    about who is on the list, the safe answer is the broader one, and the
    attorney will decide it.</p>

    <h2>Fifteen days, and what that means for a closing date</h2>
    {answer("Fifteen days is a floor, not a target. Delivery rules and weekends mean the "
            "practical gap between sending the notice and being able to close is usually "
            "a little longer, and a purchase agreement that ignores it will miss its own "
            "deadline.")}

    <p>This is the single most common scheduling mistake in a probate sale, and
    it is entirely avoidable. If a contract is written with a 14-day close on an
    estate that has not yet sent the notice, the close date was wrong the day it
    was signed. We build the notice period into the timeline rather than
    pretending it is not there, which is part of why we quote the timelines we
    do on an estate sale instead of promising the same fortnight we would on an
    ordinary house.</p>

    <h2>What an objection actually does</h2>
    {answer("An objection does not cancel the sale by itself. It removes the shortcut: the "
            "representative can no longer act on notice alone, and the question goes in "
            "front of the judge, who decides.")}

    <p>Heirs sometimes believe an objection is a veto, and representatives
    sometimes believe it is a formality. Neither is right. It converts an
    administrative step into a contested one, with the delay and the legal cost
    that implies. Which is the strongest argument for the thing we keep saying
    on these pages: have the family conversation before the notice goes out, not
    after. A sale the siblings have already discussed rarely draws an
    objection.</p>

    <h2>What the notice has to say</h2>
    {answer("A Notice of Proposed Action identifies the estate and the representative, "
            "describes the action proposed in enough detail that a recipient can judge "
            "it, and states the date on or after which it may be taken. There is a "
            "Judicial Council form for it.")}

    <p>&ldquo;In enough detail that a recipient can judge it&rdquo; is doing the work in that
    sentence. A notice saying only that the representative intends to sell real
    property gives an heir nothing to object to or accept. One that names the
    property and the material terms gives them a real decision, which is the
    point of the procedure and also the version least likely to be fought
    about later.</p>

    <h2>The faster version</h2>
    <p>Where a family is genuinely in agreement, interested persons can consent
    to the proposed action or waive notice of it, and the 15 days stop being a
    constraint. The attorney prepares the consents. This is the quickest a
    probate sale moves, and it depends entirely on something no document can
    manufacture: everyone actually being on side. If the consents are difficult
    to collect, that is information. It usually means the conversation has not
    really happened yet.</p>

    {_rel("full-vs-limited-authority", "multiple-heirs", "court-confirmation")}
""",
    faq=[
        ("Can heirs waive the notice?",
         "<p>An interested person can consent to a proposed action or waive notice of it, which is common where a family is in agreement and wants to move. The attorney prepares it. It is the fastest version of this step and it depends entirely on everyone being genuinely on side.</p>"),
        ("Does a Notice of Proposed Action go to the court?",
         "<p>The notice itself goes to the people entitled to it rather than being a petition to the judge, and proof of having given it is kept for the file. The whole point of the procedure is that the court is not asked to schedule a hearing.</p>"),
        ("What if an heir cannot be found?",
         "<p>That is a real problem and it needs the attorney, not a workaround. There are procedures for it, but guessing at an address or deciding somebody does not need telling is how a completed sale gets unwound later.</p>"),
    ]))

# ════════════════════════════════════════════════════════════════════
# 5. Court confirmation and overbidding.
# ════════════════════════════════════════════════════════════════════
PAGES.append(_page(
    "court-confirmation", "Court confirmation",
    "Probate Court Confirmation and Overbidding in California | HARDT",
    "How a court-confirmed probate sale works, the 90 percent of appraised value rule, and the statutory overbid formula under Probate Code 10311 with worked numbers.",
    "Court confirmation and overbidding",
    "In a confirmed sale, the accepted offer is a starting point. Somebody can turn up on the day and beat it.",
    f"""
    {answer("Where a sale needs court confirmation, the accepted offer goes to a hearing, "
            "and anyone may bid against it there. The first overbid must exceed the "
            "accepted price by 10 percent of the first $10,000 plus 5 percent of the "
            "remainder (" + _sec(10311) + "). The court confirms the highest acceptable bid.")}

    <p>This surprises buyers and it unsettles sellers, so it is worth setting
    out exactly. A court-confirmed sale is not really an agreement between two
    people. It is an agreement that becomes an auction floor.</p>

    {keyfacts([
        ("When it applies", "Limited authority, or where the representative chooses confirmation"),
        ("Minimum price", f"At least 90% of the probate referee&rsquo;s appraised value ({_sec(10503)})"),
        ("First overbid", f"10% of the first $10,000, plus 5% of the balance ({_sec(10311)})"),
        ("Later increments", "Set by the court on the day"),
        ("The court&rsquo;s discretion", "It may decline all bids and order a new sale"),
    ])}

    <h2>The overbid formula, with numbers</h2>
    {answer("On an accepted offer of $500,000 the first overbid must reach $525,500: "
            "$500,000 plus $1,000 (10 percent of the first $10,000) plus $24,500 "
            "(5 percent of the remaining $490,000).")}

    <p>The formula reads oddly until you work one through, so here it is across
    prices in the range these counties actually transact in.</p>

    {table("First overbid required, by accepted offer",
           ["Accepted offer", "10% of first $10,000", "5% of the balance", "First overbid"],
           [["$300,000", "$1,000", "$14,500", "$315,500"],
            ["$400,000", "$1,000", "$19,500", "$420,500"],
            ["$500,000", "$1,000", "$24,500", "$525,500"],
            ["$650,000", "$1,000", "$32,000", "$683,000"],
            ["$750,000", "$1,000", "$37,000", "$788,000"]])}

    <p>After the first overbid, the court sets the increments for any further
    bidding on the day. {_sec(10311)} also gives the judge discretion to decline
    even a bid that meets every requirement and to order a new sale instead,
    which is a reminder that confirmation is the court exercising judgement
    rather than running a formula.</p>

    <h2>Why a seller might want this</h2>
    {answer("Competitive bidding can lift the price, and confirmation gives the "
            "representative strong cover against a later accusation that the estate was "
            "sold too cheaply. For a representative worried about the beneficiaries "
            "second-guessing them, that protection is worth real money.")}

    <p>That is the honest case for it, and it is a decent one. A sale confirmed
    in open court, above the appraisal floor, after anyone who wanted to bid was
    given the chance, is very hard to attack afterwards.</p>

    <h2>Why it costs time, and sometimes the buyer</h2>
    {answer("Confirmation adds a hearing date to the timeline, and the buyer who did the "
            "work can lose the house to someone who walked in on the day. Serious buyers "
            "price that risk in, which can mean a lower accepted offer to begin with.")}

    <p>We will go through confirmation and we will stand through an overbid. We
    will also tell you, before you accept, that the process can take the house
    away from us and that there is nothing either of us can do about it if it
    does. What we will not do is pretend our offer is safe when the statute says
    otherwise.</p>

    <h2>The shape of a confirmed sale</h2>
    <p>From accepted offer to keys, a confirmed sale runs roughly like this.
    The representative accepts an offer, subject to confirmation. A petition for
    confirmation is filed and a hearing date comes back from the court&rsquo;s
    calendar, which in these counties is the part you cannot compress. Notice
    goes out, and in most cases notice of the sale is published. At the hearing
    the court takes overbids, confirms the sale to the highest acceptable
    bidder, and signs the order. Escrow then closes on the confirmed terms.</p>

    {answer("Expect the hearing to sit several weeks out from the petition, and treat any "
            "closing date written before the hearing is set as a guess. The court&rsquo;s "
            "calendar, not the buyer or the seller, decides when a confirmed sale can "
            "close.")}

    <h2>If you are the buyer standing in that room</h2>
    <p>Bring the deposit in the form the court expects, know your ceiling before
    bidding starts, and accept that the increments after the first overbid are
    the judge&rsquo;s to set. We have walked out of these without the house. That is
    the deal you take when you bid on a confirmed sale, and a buyer who tells an
    estate otherwise is either inexperienced or managing you.</p>

    {_rel("probate-referee", "full-vs-limited-authority", "notice-of-proposed-action")}
""",
    faq=[
        ("Can I accept an offer below the appraisal?",
         "<p>Not in a confirmed sale: it has to reach at least 90 percent of the appraised value. If the house genuinely is not worth the appraisal, because of condition or because the market moved, that is a matter to raise with the attorney, who may need to go back to the court.</p>"),
        ("Do I have to pay a commission in a confirmed sale?",
         "<p>Agents' and brokers' commissions in a confirmed sale are subject to court approval, which is one of the requirements that attaches to this route. It is not a private negotiation in the way it is on an ordinary sale.</p>"),
        ("Who can show up to overbid?",
         "<p>Any responsible person whose bid meets the statutory minimum and complies with the law. In practice it is usually investors who follow the probate calendar. On an unremarkable house in average condition, overbids are far less common than the possibility suggests.</p>"),
    ]))

# ════════════════════════════════════════════════════════════════════
# 6. Multiple heirs.
# ════════════════════════════════════════════════════════════════════
PAGES.append(_page(
    "multiple-heirs", "When heirs disagree",
    "Selling an Inherited House When the Heirs Disagree | HARDT",
    "What happens when siblings inherit a house together and do not agree on selling it: who can decide, what a partition action is, and the options short of one.",
    "When the heirs do not agree",
    "This is the hardest part of most estates, and it is almost never really about the house.",
    f"""
    {answer("While the estate is still in probate, a personal representative with "
            "authority can usually sell the house without unanimous agreement, subject to "
            "notice and any objection. Once the property has been distributed, the heirs "
            "are co-owners and a sale generally needs all of them, or a partition "
            "action.")}

    <p>Where the estate is in the process makes all the difference, and families
    frequently do not realise the window has closed until it has.</p>

    {keyfacts([
        ("During probate", "The representative acts for the estate, with notice to the heirs"),
        ("After distribution", "The heirs own it jointly and each has a say"),
        ("An heir&rsquo;s remedy during probate", "Object to the Notice of Proposed Action"),
        ("A co-owner&rsquo;s remedy afterwards", "Partition, which a court will generally grant"),
        ("What it costs", "Legal fees, a forced sale timetable, and usually the relationship"),
    ])}

    <h2>While the estate is still open</h2>
    {answer("The personal representative acts on behalf of the estate rather than polling "
            "the beneficiaries. Heirs are entitled to notice and can object, which sends "
            "the question to the judge, but a single unhappy sibling does not hold a "
            "veto.")}

    <p>This is not a loophole and it is not licence to steamroll anybody. The
    representative owes duties to every beneficiary and has to be able to show
    the sale was in the estate&rsquo;s interest. But an estate in which no decision
    can be made until four people agree is an estate that pays carrying costs
    indefinitely, and the law does not require that.</p>

    <h2>Once the house has been distributed</h2>
    {answer("The heirs become co-owners in their own right. From that point a sale "
            "generally needs all of them to sign, and a co-owner who will not can only be "
            "overcome by a partition action in court.")}

    <p>Partition is the remedy, and California courts will generally grant it:
    a co-owner is entitled not to be locked into property with someone against
    their will. It is also slow, public, and expensive, and the costs commonly
    come out of the sale proceeds, which means everybody pays for it including
    the people who wanted to sell all along. It is a real option and a poor
    first move.</p>

    <h2>The options before anyone calls a litigator</h2>
    <p>Most of these disagreements are not about valuation. They are about one
    sibling living in the house, or having cared for the parent, or not being
    ready. Named plainly, they usually have arrangements that fit them:</p>
    <ul>
      <li><strong>One heir buys the others out.</strong> Often the cleanest
      answer where they can finance it, and a current valuation makes the
      conversation concrete rather than personal.</li>
      <li><strong>Sell, and adjust the split.</strong> Where one heir has
      carried costs, paid the taxes or maintained the property, the accounting
      can reflect it instead of the argument standing in for it.</li>
      <li><strong>Agree a date rather than a decision.</strong> &ldquo;Not yet&rdquo; is
      frequently the real position. A date everyone has signed up to is far
      easier to hold than an open-ended wait.</li>
      <li><strong>Mediation.</strong> Cheaper than partition by an order of
      magnitude, and it is aimed at the thing that is actually in dispute.</li>
    </ul>

    <h2>Where we fit, and where we do not</h2>
    <p>We will hold a number while a family works this out, and we are happy to
    put it in writing so everyone is looking at the same figure instead of
    three different guesses. What we will not do is take a side, lean on the
    holdout, or turn up as the reason somebody has to decide this week. If the
    family needs six months, the number can wait six months. A house is worth
    less than the people arguing about it.</p>

    <h2>What a partition action actually involves</h2>
    {answer("A court divides the property or, far more commonly with a single house, "
            "orders it sold and the proceeds split. A referee may be appointed to conduct "
            "the sale. Costs and fees typically come out of the proceeds before anyone "
            "is paid.")}

    <p>Dividing a house physically is almost never possible, so partition of a
    family home means partition by sale. The practical consequences are worth
    stating plainly: the timetable belongs to the court, the sale is conducted
    to satisfy the court rather than to maximise the price, and the legal costs
    of both sides frequently come off the top. An heir who &ldquo;wins&rdquo; a partition
    often receives less than they would have from the sale they refused.</p>

    <h2>The carrying cost nobody budgets for</h2>
    <p>While this is unresolved the estate or the co-owners are paying property
    taxes, insurance at vacancy rates, utilities enough to keep the place from
    deteriorating, and whatever the house demands when a roof or a water heater
    decides the argument is a good moment to fail. Across a year on an ordinary
    house in these counties that is a meaningful share of what the siblings are
    arguing over. It is worth putting an actual figure on it early, because it
    reframes the dispute from a matter of principle into a monthly number
    everyone is paying.</p>

    {_rel("notice-of-proposed-action", "full-vs-limited-authority", "small-estate-options")}
""",
    faq=[
        ("Can one sibling force a sale?",
         "<p>During probate, the representative can generally sell without unanimity, subject to notice and objection. After distribution, a co-owner can force a sale through a partition action, which a court will usually grant, though it is slow and the costs typically come out of the proceeds.</p>"),
        ("One sibling lives in the house and will not leave. What then?",
         "<p>It depends on whether the estate is still open and on what right they are there under. It is a legal question with a real answer and it needs the estate's attorney rather than a family vote. We have bought houses with an occupant in place before; it is a situation, not an impasse.</p>"),
        ("We agree on selling but not on price. Does that help?",
         "<p>Enormously, and it is the easier disagreement. Get two or three real numbers in writing, ours included, and compare them against each other rather than against what somebody hoped. Most price arguments dissolve the moment there is something concrete to look at.</p>"),
    ]))

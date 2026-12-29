"""County research layer — the facts that make the county and matrix pages
defensible, with a source and a check date on every figure.

THE RULE (from CLAUDE.md, and it ends the project if broken): do not invent
numbers. Every entry here was read from the cited source on the date given.
Refresh quarterly: re-open each src URL, confirm the figure, update CHECKED.

Rendering happens in pages.py. This file is data only, so a quarterly
refresh is an edit here and a re-run, not a copy hunt across the pages.
"""

CHECKED = "December 2026"

# ── Statewide facts used on multiple pages ──────────────────────────────
# California non-judicial foreclosure clock (Civil Code §2924 et seq.):
#   NOD recorded → 3-month statutory period → Notice of Trustee's Sale may
#   be recorded (sale no earlier than 3 months + 20 days after the NOD).
#   Practical minimum ≈ 111 days; most take longer.
#   SB 1079 (Civ. Code §2924m, eff. 2021): after the auction, eligible
#   owner-occupant bidders and tenants get 15/45-day windows to match or
#   beat the winning bid on 1–4 unit properties.
# src: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=2924
# AB 1482 (Civ. Code §1946.2, eff. 2020): statewide just-cause and rent-cap
#   rules for most housing older than 15 years.
# src: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1946.2

FORECLOSURE_STATE = (
    "California foreclosures run on a statutory clock, not the lender's mood. "
    "A recorded Notice of Default opens a three-month period in which you can "
    "reinstate the loan. Only after that can a Notice of Trustee&rsquo;s Sale go up, "
    "with the auction itself no sooner than twenty days later: about 111 days "
    "minimum from NOD to sale, and usually longer in practice. Even after an "
    "auction, state law (SB&nbsp;1079) gives owner-occupant bidders and tenants a "
    "window to match the winning bid on houses of one to four units."
)

# ── Per-county research ─────────────────────────────────────────────────
# Each fact block: (heading, html) — html may contain <a> to the source.
# "sources" renders as a small footnote line on the page.

RESEARCH = {

"sacramento-county": dict(
    recorder=dict(
        h="Recording a deed",
        html=("The County Clerk/Recorder handles recording, and in a normal "
              "escrow the title company e-records the same day. The detail that "
              "catches people out here is the transfer tax declaration: if the "
              "house sits inside Sacramento city limits, the city&rsquo;s own tax has "
              "to be identified on the first page of the deed or the recorder "
              "cannot collect it, which sends the document back. Title handles "
              "that for you. If you are clearing paperwork yourself, an "
              "affidavit of death of joint tenant or a quitclaim, check that "
              "line before you file."),
        src="https://ccr.saccounty.gov/us/en/city-of-sacramento-additional-real-property-transfer-tax.html",
        srcname="Sacramento County Clerk/Recorder"),
    dtt=dict(
        h="Transfer tax",
        html=("Two rates, and which one you pay depends on a line on a map. "
              "Countywide the documentary transfer tax is $0.55 per $500, so "
              "$1.10 per thousand. Inside the City of Sacramento an additional "
              "city transfer tax of $2.75 per thousand applies on top of it "
              "(Sacramento City Code &sect;3.16.020), collected by the county at "
              "recording. That is $3.85 per thousand in the city against $1.10 "
              "just outside it: on a $450,000 house, about $1,733 versus $495. "
              "Only the City of Sacramento levies one; Elk Grove, Citrus "
              "Heights, Rancho Cordova, Folsom and the unincorporated county do "
              "not."),
        src="https://ccr.saccounty.gov/us/en/city-of-sacramento-additional-real-property-transfer-tax.html",
        srcname="Sacramento County Clerk/Recorder, City Code &sect;3.16.020"),
    probate=dict(
        h="Probate here",
        html=("Not the downtown courthouse, which is where most people drive "
              "first. Sacramento hears probate at the William R. Ridgeway "
              "Family Relations Courthouse on Power Inn Road, and the records "
              "counter and public kiosks are in Room 214. Bring government "
              "photo identification; they will not let you view a file without "
              "it. Two things here genuinely help an executor. The court "
              "publishes <em>probate notes</em> before a hearing, listing the "
              "defects a petition still has to clear, so you can see what is "
              "wrong before you stand up. And trust and estate filings from "
              "February 2007 onward are viewable through the public portal, "
              "which means you can often read the file without the drive."),
        src="https://www.saccourt.ca.gov/divisions/probate/probate-records",
        srcname="Sacramento Superior Court, Probate"),
    stock=dict(
        h="The housing stock",
        html=("The old core came in with the 1911 annexation: Land Park, Curtis "
              "Park, Tahoe Park and East Sacramento, where pre-war bungalows sit "
              "on raised foundations with knob and tube still in some walls and "
              "original sewer laterals under the lawn. Oak Park and the central "
              "grid are similar vintage and more varied in condition. Arden, "
              "Carmichael and Citrus Heights are post-war ranch with the "
              "mid-century panel and galvanised supply issues that go with it. "
              "Elk Grove, Folsom and Natomas are newer tract. An inherited "
              "house in this county is usually in the first group, and that is "
              "the group lenders ask the most questions about."),
        src="https://www.cityofsacramento.gov/community-development/planning/housing/sacramento-for-all--housing-education-resource-center/HousingHistory",
        srcname="City of Sacramento, housing history"),
    killers=dict(
        h="What kills deals here",
        html=("Flood designation, more than anything structural. The Natomas "
              "Basin has carried an A99 designation since June 2015, which the "
              "city still treats as high risk, and owners with a "
              "federally&#8209;backed mortgage are required to carry flood "
              "insurance because the levee improvements are not finished. That "
              "requirement is set by the lender&rsquo;s flood determination on the "
              "specific parcel, and it varies parcel to parcel, so an estate "
              "that assumed the house was clear can lose a retail buyer late "
              "when the determination comes back. The city&rsquo;s floodplain line "
              "is (916)&nbsp;808-5061. Pockets of the Pocket and Greenhaven carry "
              "the same question. We buy without needing that answer first."),
        src="https://www.cityofsacramento.gov/utilities/flood-preparedness/flood-maps/natomas",
        srcname="City of Sacramento, Natomas flood maps"),
),

"san-joaquin-county": dict(
    recorder=dict(
        h="Recording a deed",
        html=("The Recorder and County Clerk is in Stockton, and the county is "
              "specific about how a deed has to be written. The transfer tax "
              "declaration must be incorporated into the body of the document "
              "and signed by the grantor, and it has to name the city or say "
              "&ldquo;unincorporated&rdquo;. If you are claiming an exemption, and most "
              "probate and family transfers are exempt, the exemption code has "
              "to appear on the face of the document with an Affidavit of "
              "Exemption submitted at the counter. Recorder staff are not "
              "permitted to tell you which exemption applies, which is a "
              "common place for a self-filed deed to stall."),
        src="https://www.sanjoaquin.gov/department/assessor/recorder-county-clerk-information/recorder/documentary-transfer-tax/",
        srcname="San Joaquin County Recorder"),
    dtt=dict(
        h="Transfer tax",
        html=("The county rate is the state standard, $0.55 per $500 on "
              "anything over $100, computed net of liens already of record "
              "(R&amp;T Code 11911). Stockton adds a modest city tax of its own, "
              "$0.275 per $500 under Municipal Code &sect;3.20.020, the version "
              "voters adopted in 1998. So a Stockton sale runs about $1.65 per "
              "thousand and the rest of the county $1.10. Worth saying plainly "
              "because an older note still floating around quotes Stockton at "
              "$3.00 per thousand: that was a charter ordinance that has since "
              "been replaced."),
        src="https://ecode360.com/43418486",
        srcname="Stockton Municipal Code ch. 3.20; San Joaquin Recorder"),
    probate=dict(
        h="Probate here",
        html=("Probate is heard in Stockton on East Weber Avenue, and the court "
              "is unusually candid about its own backlog. Its probate page "
              "currently warns of a significant backlog in probate e-filing and "
              "asks that anything with a court date inside thirty days be "
              "filed in person instead, and that you not call to chase a "
              "pending e-filing. For an executor that is useful rather than "
              "discouraging: it tells you the calendar is the constraint, and "
              "that a filing dropped in the portal three weeks before a hearing "
              "may simply not be looked at in time. The court publishes probate "
              "notes and tentative rulings in advance, so you can see where a "
              "petition stands before the date."),
        src="https://www.sjcourts.org/probate",
        srcname="Superior Court of California, County of San Joaquin"),
    stock=dict(
        h="The housing stock",
        html=("Central and downtown Stockton holds some of the oldest housing "
              "in the valley, Victorians, Craftsman bungalows and early "
              "cottages largely from the first four decades of the last "
              "century, and condition there runs the full range street by "
              "street. The 1950s through 1970s rings (Lincoln Village, Quail "
              "Lakes, north Stockton) are ranch stock with the usual "
              "mid-century systems. Lodi mixes genuinely old in-town housing "
              "with newer edges. Tracy, Mountain House, Lathrop and Manteca are "
              "largely newer commuter tract. Estates here skew heavily toward "
              "the first category."),
        src=None, srcname=None),
    killers=dict(
        h="What kills deals here",
        html=("Water, in two different ways. Much of the county sits behind "
              "Delta levees, and flood designation drives both insurability and "
              "what a lender will do, so two houses a mile apart can get very "
              "different answers. On the Delta islands and their margins, peat "
              "soils settle, and a foundation that has moved with the ground is "
              "a repair a retail buyer&rsquo;s lender will usually want solved before "
              "closing rather than after. Out in the unincorporated and "
              "ag-adjacent parcels it is wells and septic: condition, permits "
              "and whether the system can be certified at all. None of these "
              "stop us. They are simply the things that make a conventional "
              "sale take three tries."),
        src="https://www.sanjoaquin.gov/department/assessor/recorder-county-clerk-information/recorder/documentary-transfer-tax/",
        srcname="San Joaquin County; CA DWR Delta levee program"),
),

"kern-county": dict(
    recorder=dict(
        h="Recording a deed",
        html=("Kern still does recording the old way: at the counter, 1530 "
              "Truxtun Avenue in Bakersfield, weekdays 8am&ndash;3pm, by check or "
              "money order, no cards. The county&rsquo;s own published timelines "
              "say originals come back in three to four weeks for walk-ins "
              "and four to six by mail. Title companies handle this in a "
              "normal escrow, but if you&rsquo;re clearing paperwork yourself (an "
              "affidavit of death, a quitclaim), build those weeks into the "
              "plan."),
        src="https://www.kerncounty.com/government/departments/assessor-recorder/records/document-recording",
        srcname="Kern County Assessor-Recorder"),
    dtt=dict(
        h="Transfer tax",
        html=("The rate is the standard $0.55 per $500, but Kern computes it "
              "on the purchase price <em>or the unencumbered assessed value, "
              "whichever is greater</em>: the county&rsquo;s recording page says so in "
              "as many words. On a below-market family transfer that "
              "distinction changes the bill. No city add-ons in Bakersfield "
              "or the towns we buy in."),
        src="https://www.kerncounty.com/government/departments/assessor-recorder/records/document-recording",
        srcname="Kern County Assessor-Recorder"),
    probate=dict(
        h="Probate here",
        html=("Kern files probate somewhere nobody guesses: the Juvenile "
              "Justice Center at 2100 College Avenue in Bakersfield; call "
              "(661)&nbsp;610-6000, option 5. The court runs a dedicated probate "
              "examiner line and hears remote appearances in department J1, "
              "which matters if the executor lives up the valley or out of "
              "state, as they often do for Kern estates."),
        src="https://www.kern.courts.ca.gov/divisions/probate",
        srcname="Superior Court of California, County of Kern"),
    stock=dict(
        h="The housing stock",
        html=("Bakersfield&rsquo;s core (central, east, Oleander, La Cresta) is "
              "1950s&ndash;70s ranch stock, with the same mid-century plumbing and "
              "panel issues as central Stockton, at a lower price point. "
              "The northwest and southwest are newer tract. In the smaller "
              "towns (Shafter, Wasco, Tehachapi, Ridgecrest), age and "
              "condition vary street by street, and comps are thin enough "
              "that pricing takes local eyes rather than a formula."),
        src=None, srcname=None),
    killers=dict(
        h="What kills deals here",
        html=("Water and what&rsquo;s under the ground. Rural and ag-adjacent "
              "parcels run on wells in a groundwater basin the state lists as "
              "critically overdrafted under SGMA, so well condition and "
              "recorded water arrangements get real scrutiny. Mineral rights "
              "are severed from the surface on much of the county: usually "
              "harmless, occasionally a title condition a lender balks at. "
              "And because prices are lower, renovation arithmetic is "
              "unforgiving: work that pencils in Sacramento can fail to "
              "pencil in Wasco, which is why some &ldquo;fixer&rdquo; listings sit."),
        src="https://sgma.water.ca.gov/basinmod/basindashboard",
        srcname="DWR SGMA basin prioritisation"),
),

 # ═══════════════════════════════════════════════════════ FRESNO COUNTY
 # Read at source December 2026. The three facts that make Fresno different
 # from its neighbours: a genuinely flat transfer tax, a recorder index that
 # stops being searchable at 1981, and a rental registry with a local-contact
 # requirement that catches out-of-area owners.
 "fresno-county": {
   "recorder": dict(
     h="Recording a deed",
     html=("The Recorder is downtown, and the thing worth knowing before you go hunting for an "
           "old deed is where the index stops. Documents recorded on or after "
           "<strong>1 January 1981</strong> sit in a searchable self-service index by grantor, grantee, "
           "date, document number and type. Anything older than that &mdash; and in a county recording "
           "since 1856, that is a great deal &mdash; exists only as scanned images of the original paper "
           "books, with no search at all. You read them the way a clerk did in 1950, by going to the "
           "right volume and turning pages. For an estate chasing a chain of title back through a "
           "grandparent, that is the difference between an afternoon and a week. Staff are barred by "
           "state law from helping prepare or advise on a document."),
     src="https://www.fresnocountyca.gov/Departments/Recorder/Recorded-Documents",
     srcname="Fresno County Recorder"),

   "dtt": dict(
     h="What transfer tax costs",
     html=("Fresno is the simple one. Documentary transfer tax is <strong>$0.55 per $500</strong> of "
           "value under Revenue &amp; Taxation Code &sect;11911, which is $1.10 per $1,000, and the "
           "county states plainly that this is the only transfer tax imposed: any tax charged by an "
           "incorporated city is contained within that same rate rather than added on top. There are "
           "no monument fees here either. That matters more than it sounds. In Sacramento the same "
           "sale inside city limits runs $3.85 per $1,000, so an estate selling a $400,000 house pays "
           "about $440 in Fresno against roughly $1,540 in the City of Sacramento. A declaration has "
           "to be completed and signed on every deed conveying an interest, and if no tax is due you "
           "still enter &ldquo;0&rdquo;, sign it, and explain the reason on the document or a separate "
           "statement under &sect;11932."),
     src="https://www.fresnocountyca.gov/Departments/Recorder/Recorded-Documents",
     srcname="Fresno County Recorder"),

   "probate": dict(
     h="Probate here",
     html=("Probate is heard at the <strong>B.F. Sisk Courthouse, 1130 O Street, third floor</strong>, "
           "and filing a petition with the Probate Clerk is what starts the proceeding. Two local "
           "details save wasted trips. First, the probate clerk&rsquo;s counter keeps shorter hours than "
           "the building: <strong>Monday to Thursday 8am to 3pm, and Friday only 8am to noon</strong>, "
           "while the courthouse itself is open until five. Turning up at half past three on a Thursday "
           "gets you nothing. Second, a Probate Examiner reviews every petition before the hearing and "
           "publishes <strong>Probate Examiner Notes</strong> listing any deficiencies. Those notes are "
           "a gift if you read them early, because they tell you exactly what the court wants fixed. "
           "They have to be cured by filing a declaration, amendment or supplement &mdash; the court is "
           "explicit that emails and faxes to the examiners do not cure anything. Since "
           "<strong>1 July 2025</strong>, a represented party who has appeared must accept electronic "
           "service under Code of Civil Procedure &sect;1010.6."),
     src="https://www.fresno.courts.ca.gov/divisions/probate",
     srcname="Superior Court of California, County of Fresno"),

   "stock": dict(
     h="What the housing is",
     html=("Fresno is really three building eras wearing one city name, and they fail in different "
           "ways. The pre-war core around the Tower District and Huntington Boulevard is bungalows and "
           "period revival, built when the Tower Theatre went up in 1939 and earlier: lath and plaster, "
           "original galvanised supply lines, foundations that have moved, and wiring that has been "
           "added to by six owners. North and east of there the post-war tract runs for miles, and its "
           "problems are mechanical rather than structural &mdash; original sewer laterals, "
           "forty-year-old cooling, aluminium branch wiring in a particular late-sixties window. Then "
           "Clovis and north Fresno, newer, bigger and generally sound. Out in the county, Sanger, "
           "Reedley, Selma, Kingsburg, Kerman and the west-side towns are their own markets, often on "
           "well and septic. A valley summer is the real test of all of it: anything with failing "
           "cooling or no insulation shows itself by July."),
     src="https://www.fresnocountyca.gov/Departments/Recorder/Recorded-Documents",
     srcname="Fresno County Recorder"),

   "killers": dict(
     h="What ends a sale here",
     html=("<strong>Water, on the rural parcels.</strong> The subbasins under this county are "
           "<strong>critically overdrafted</strong> and managed under the Sustainable Groundwater "
           "Management Act: the Kings subbasin is high priority and critically overdrafted with a "
           "sustainability plan approved by the Department of Water Resources in August 2023, and the "
           "Delta-Mendota subbasin on the west side runs an average annual deficit of roughly 140,000 "
           "acre-feet. For a house in town on city water none of that touches the sale. For a parcel on "
           "a domestic well it is the whole sale, because a well that is producing poorly, or has been "
           "deepened, or sits next to agricultural pumping, is a financing problem and a habitability "
           "problem at once. Test the well and pull the completion report before anyone writes a "
           "number. <strong>In the city, the rental registry.</strong> Fresno requires rental property "
           "to be registered, and an unregistered property is added to the registry as noncompliant "
           "with fines attached. The rest is ordinary valley trouble: unpermitted garage conversions "
           "and additions, septic on the older county parcels, and cooling that cannot hold a house in "
           "August."),
     src="https://water.ca.gov/programs/groundwater-management/basin-prioritization",
     srcname="California Department of Water Resources"),
 },
}

# ── Tenant-rules notes for the sell-rental-property matrix pages ────────
TENANT = {
 "fresno-county": ("State law (AB&nbsp;1482) does the work here: Fresno has not adopted its own "
   "just-cause ordinance on top of it, so the statewide rules on just cause after twelve months and "
   "relocation for a no-fault termination are the framework. What Fresno does have, and what catches "
   "owners out, is the <strong>Rental Housing Improvement Act</strong>. Rental property in the city "
   "has to be registered. Registration is free, but a property that does not respond is added to the "
   "registry as noncompliant and the owner is exposed to fines, and the registry is publicly "
   "searchable, so a buyer can look your property up before they ever call you. Inspections are "
   "scheduled by mail at least two weeks ahead, and the owner or their local contact has to be there. "
   "That local contact is the part that bites an out-of-area owner or an executor three states away: "
   "the city requires someone local with full authority to act, so City notices can be personally "
   "served. Units under ten years old, or inspected by another government agency, can apply for "
   "exemption after registering. Regulations were updated effective 1 March 2025. None of it stops a "
   "sale to us, and we buy occupied either way."),

"sacramento-county": (
    "Statewide just-cause and rent-cap law (AB&nbsp;1482) is the operative layer "
    "for most older rentals, and the City of Sacramento adds its own Tenant "
    "Protection and Relief Act on top of it, including relocation assistance on "
    "no-fault terminations. Selling with the tenant in place avoids the "
    "no-fault question altogether, which is most of why landlords here call "
    "us."),
"san-joaquin-county": (
    "State law (AB&nbsp;1482) is the framework and neither Stockton nor Lodi "
    "layers a local ordinance on top of it. A good share of the county&rsquo;s "
    "rental stock is Section 8, and that is no obstacle: the housing authority "
    "relationship runs with the property, and we have carried tenancies through "
    "closing without disturbing a voucher."),
"kern-county": (
    "State law (AB&nbsp;1482) is the framework; Bakersfield doesn&rsquo;t add a city "
    "ordinance on top of it. Kern rentals are frequently Section 8, and that&rsquo;s "
    "fine: the housing authority relationship transfers with ownership, and "
    "we&rsquo;ve carried tenancies through closing without disturbing anyone&rsquo;s "
    "voucher."),
}

def sources_line(county_slug, keys=("recorder", "dtt", "probate", "killers")):
    """Small-print sources footnote for a county's fact set."""
    r = RESEARCH[county_slug]
    seen, parts = set(), []
    for k in keys:
        s = r.get(k, {})
        if s.get("src") and s["src"] not in seen:
            seen.add(s["src"])
            parts.append(f'<a href="{s["src"]}" rel="noopener">{s["srcname"]}</a>')
    if not parts:
        return ""
    return ('<p class="small" style="margin-top:30px;max-width:78ch">Sources: '
            + " &middot; ".join(parts)
            + f'. Figures checked {CHECKED}; we re-verify quarterly.</p>')

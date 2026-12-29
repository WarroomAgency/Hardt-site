"""The 16 county × service matrix pages — unique copy per intersection.

The 40% rule (CLAUDE.md): at least 40% of each page must be unique to that
county AND service. The test: if you could swap the county name and the page
would still be accurate, it isn't finished. Every block below is written
against that test — the local facts come from tools/research.py, where each
figure carries a source and a check date.

Structure per entry:
  h1, title, desc, lede      — head/meta, unique
  intro                      — 2–3 paragraphs, unique to the intersection
  facts                     , which research keys to surface, in order
  narr_h, narr               — "how it plays out here" narrative, unique
  faq                        — 3 Q&As, unique to the intersection
"""

# A closing paragraph for the narrative section, unique per page. Split out
# so the main entries stay readable. Foreclosure pages don't need one — the
# statutory-clock paragraph already carries them past the word floor.
NARR_EXTRA = {
("fresno-county", "inherited-house"):
  "<p>One quiet piece of good news for a Fresno estate: transfer tax here is about as low as "
  "California gets, and no city in the county stacks its own on top. An estate selling a $400,000 "
  "house pays roughly $440, against about $1,540 for the same sale inside the City of Sacramento. It "
  "is not a reason to sell. It is simply one line that will not surprise you.</p>",
("fresno-county", "sell-rental-property"):
  "<p>If the units are under ten years old, or another government agency already inspects them, the "
  "city allows an application for exemption once registration is done. Worth checking before you "
  "assume an inspection is coming.</p>",

("sacramento-county", "sell-my-house-fast"):
  "<p>One thing we will say plainly, because it cuts against our own interest: the retail market "
  "in this county is steadier than in most of the places we work. State government payrolls keep "
  "demand on the ground even in a slow year, so a sound, well-presented house in Land Park or "
  "Folsom usually can be listed successfully. If that is your house, list it. Our offer is for "
  "the house that needs sixty thousand dollars of work before a lender will look at it, or for "
  "the owner who cannot manage a four-month escrow from another state.</p>",
("sacramento-county", "inherited-house"):
  "<p>Two situations come up here often enough to name. The first is heirs in three different "
  "states, which the court&rsquo;s public portal makes far easier than it used to be: the file can be "
  "read from anywhere, so nobody has to take the word of whichever sibling lives closest. The "
  "second is harder. Often someone is still living in the house, a surviving partner, an adult "
  "child, a long-term lodger with no lease. That is a human problem before it is a legal one, and "
  "it does not have to be solved before we price the house. We buy occupied, we talk to whoever "
  "is there like an adult, and nobody gets served papers by surprise because of us.</p>",
("sacramento-county", "sell-rental-property"):
  "<p>Worth being concrete about why the city&rsquo;s rules push these calls our way. Inside Sacramento, "
  "ending a tenancy for a no-fault reason can carry relocation assistance on top of the notice "
  "period, and the clock and the cost both land on the owner. Selling with the tenant in place "
  "removes that question entirely rather than managing it: there is no termination, so there is "
  "nothing to pay relocation on, and the tenant keeps their home. That is a better outcome for "
  "everyone than a vacancy engineered to make a house easier to sell.</p>",
("kern-county", "sell-my-house-fast"):
  "<p>The smaller towns deserve their own sentence. Shafter and Wasco run on ag and logistics "
  "payrolls, Tehachapi on the pass economy, Ridgecrest on the base, and each has streets "
  "where the buyer pool is a handful of people a year. That thinness is exactly where a "
  "committed cash buyer changes a seller&rsquo;s outcome most: we don&rsquo;t need a second bidder to "
  "show up before we can act, and our offer doesn&rsquo;t evaporate when a lender reads the town&rsquo;s "
  "name.</p>",
("kern-county", "inherited-house"):
  "<p>Kern estates also surface a generational quirk: houses bought in the &rsquo;60s and &rsquo;70s and "
  "never refinanced, meaning title is clean but paperwork is ancient. A deed in a maiden "
  "name, a decades-old trust never funded, a co-owner long gone. Title companies here know "
  "these patterns well, and most clear with an affidavit and patience. Budget the weeks, not "
  "months, and remember the recorder&rsquo;s counter timeline when planning them.</p>",
("kern-county", "sell-rental-property"):
  "<p>The yield math cuts one more way worth naming: because Kern buildings are cheap relative "
  "to their rents, they attract buyers who&rsquo;ve never operated here and price off a spreadsheet. "
  "When their assumptions crack: a turnover, a big system bill. They renegotiate or vanish. "
  "Our renovation history in this county is the reason our number survives contact with the "
  "building. Ask us what we&rsquo;ve spent on comparable roofs here; we&rsquo;ll tell you to the dollar.</p>",
}

# A fourth FAQ per page, split out so the main entries above stay readable.
# Each is unique to its county-service intersection — no recycling.
FAQ_EXTRA = {
("fresno-county", "inherited-house"):
  ("We cannot find an old deed in the county index. What now?",
   "<p>If it was recorded before 1981 that is expected rather than alarming: the searchable index "
   "begins there, and older records are scanned images of the original books with no search. They are "
   "findable, just slowly, and a title officer or estate attorney does this routinely. Build the extra "
   "time into your expectations rather than into a closing date you have already promised "
   "somebody.</p>"),
("fresno-county", "sell-my-house-fast"):
  ("The house is on a well. Does that change things?",
   "<p>It changes what we check, not whether we are interested. The subbasins here are critically "
   "overdrafted, so we want the well tested and the completion report pulled before anybody commits to "
   "a number. If it is a strong well we price it as a straightforward county property. If it is "
   "marginal, we would both rather know at the start.</p>"),
("fresno-county", "stop-foreclosure"):
  ("Can I check what has been recorded against my house myself?",
   "<p>Yes, and you should. The county&rsquo;s self-service index covers documents from 1 January 1981 "
   "onward, searchable by name and date. Anything recorded against your property, a Notice of Default "
   "included, appears there with its date. That date is the fact everything else depends on, so it is "
   "worth ten minutes of your own time rather than taking a letter&rsquo;s word for it.</p>"),
("fresno-county", "sell-rental-property"):
  ("I inherited a rental in Fresno and I live out of state. What should I know?",
   "<p>Two things, quickly. The city expects rental property to be registered and expects a local "
   "contact with authority to act for the owner, which an out-of-state heir usually does not have. And "
   "if the estate is still open, whether you can sell at all depends on the authority in the Letters. "
   "Neither stops the property being sold as it stands, and we buy occupied rentals out of estates "
   "regularly, but both are far better handled early than at closing.</p>"),

("sacramento-county", "sell-my-house-fast"):
  ("How do I find out if the house is in a flood zone?",
   "<p>The city runs a floodplain line on (916)&nbsp;808-5061 and FEMA publishes the rate maps, but the answer that actually governs a sale is the lender&rsquo;s flood determination on your specific parcel, and neighbouring parcels can come back differently. If you are selling to us you do not need to chase it first. If you are listing, get a determination through your title company early rather than discovering it with a buyer attached.</p>"),
("sacramento-county", "inherited-house"):
  ("The house is in a trust rather than probate. Is that easier?",
   "<p>Usually much easier. A successor trustee can generally sell on the trust&rsquo;s own timeline without the court&rsquo;s calendar, which means none of the Power Inn Road scheduling applies. Title will want the trust document and a death certificate. The sale itself runs like any other as-is purchase: one walkthrough, contents in place, your schedule.</p>"),
("sacramento-county", "stop-foreclosure"):
  ("My lender added insurance to my loan and the payment jumped. What is that?",
   "<p>Force-placed insurance. If a policy lapses, or if a flood determination says coverage is required and none is in place, the servicer buys cover itself and bills it to the loan. It is typically far more expensive than a policy you would arrange, and it is a common reason arrears accelerate faster than people expect around here. Ask the servicer in writing what triggered it, and whether proof of your own policy will remove it.</p>"),
("sacramento-county", "sell-rental-property"):
  ("Can I sell if the tenancy is covered by just-cause rules?",
   "<p>Yes, and that is rather the point. Just-cause rules govern ending a tenancy, not selling the property. Because the tenant stays and the tenancy transfers untouched, no just-cause reason is needed and no relocation payment is triggered. Selling occupied is the route that keeps you clear of all of it.</p>"),
("san-joaquin-county", "sell-my-house-fast"):
  ("Are there levee or reclamation district assessments on the property?",
   "<p>In parts of the county, yes. Land behind Delta levees often sits in a reclamation or assessment district that charges for levee maintenance, and it appears on the tax bill rather than in the loan. It is not a dealbreaker and it does not change our interest; it is simply something we read off the bill and price, instead of letting a buyer find it in escrow.</p>"),
("san-joaquin-county", "inherited-house"):
  ("Some of the heirs want to sell and some do not. What then?",
   "<p>That is a legal question before it is ours, and the answer depends on whether the estate is still in probate, where a representative with authority can usually sell, or already distributed, where the heirs are co-owners and a sale generally needs all of them or a partition action. We will happily hold a number while a family works it out. What we will not do is take sides or lean on the holdout.</p>"),
("san-joaquin-county", "stop-foreclosure"):
  ("There is a second mortgage or a HELOC as well. Does that change anything?",
   "<p>It changes the arithmetic, not the route. Junior liens are paid in order out of escrow, and if the price does not cover the second, that lender has to agree to release for less before a sale can close. Sometimes they will. It is worth starting that conversation early because it is the slowest part of the file, and a trustee&rsquo;s sale date does not wait for it.</p>"),
("san-joaquin-county", "sell-rental-property"):
  ("The tenant is a relative and pays under market. Is that a problem?",
   "<p>No, and it is more common than people admit. We price the building on what it actually produces, not on a market rent nobody is paying. If the family member is to stay on, the tenancy transfers as it is and we will put the arrangement in writing so everyone knows where they stand. If they are planning to leave anyway, tell us and we will price it either way.</p>"),
("kern-county", "sell-my-house-fast"):
  ("Half the houses here cool with swamp coolers. Do you mark that down?",
   "<p>We price it as the system it is: evaporative cooling is normal for Kern&rsquo;s climate and buyers here expect it. What moves the number isn&rsquo;t the cooler on the roof, it&rsquo;s the condition of what&rsquo;s under it: roof penetrations, duct state, and whether summer electrical load has been doing damage. That&rsquo;s a walkthrough question, not a penalty.</p>"),
("kern-county", "inherited-house"):
  ("The estate includes oil royalty payments tied to the land. What happens to those?",
   "<p>Usually they&rsquo;re severed rights the estate can keep or distribute separately from the house. Selling the surface doesn&rsquo;t automatically sell the minerals, and Kern title reads this clearly. Tell your probate attorney they exist so the inventory captures them; on our side, the house sale simply proceeds around them.</p>"),
("kern-county", "stop-foreclosure"):
  ("My income is seasonal (oilfields, ag). Do lenders account for that?",
   "<p>Loss-mitigation departments can, if you ask formally. Forbearance and modification programmes exist precisely for income interruption, and a HUD counsellor can help you present seasonal income properly. Start that conversation in writing, early. If the numbers still don&rsquo;t work, a controlled sale beats an auction, and we&rsquo;ll tell you honestly which side of that line your numbers sit.</p>"),
("kern-county", "sell-rental-property"):
  ("My tenants pay cash and there&rsquo;s no written lease. Deal-breaker?",
   "<p>No: a cash month-to-month tenancy is still a tenancy, and it transfers like any other. We&rsquo;ll document the terms that exist with a simple estoppel (who lives there, what they pay, since when), price the building on the real rent, and take over the relationship lawfully. No drama required, least of all for the tenant.</p>"),
}

M = {

# ═══════════════════════════════════ SACRAMENTO ═══════════════════════════════════

("sacramento-county", "inherited-house"): dict(
  h1="An inherited house in Sacramento County.",
  title="Sell an Inherited House in Sacramento County | HARDT",
  desc="Sacramento hears probate at the Ridgeway courthouse on Power Inn Road, not downtown. We buy inherited houses as-is, contents and all.",
  lede="Probate has its own calendar, and it is nobody&rsquo;s fault that it moves the way it does. We work to it rather than against it.",
  intro=(
    "<p>The first thing worth knowing is where to go, because almost everyone "
    "guesses wrong. Sacramento does not hear probate at the main downtown "
    "courthouse. It hears it at the William R. Ridgeway Family Relations "
    "Courthouse on Power Inn Road, and the records counter and the public "
    "kiosks are in Room 214. Bring a government photo ID, because they will "
    "not open a file for you without one.</p>"
    "<p>The second thing is genuinely useful. Before a hearing, the court "
    "publishes <em>probate notes</em> on the case: a list of the defects a "
    "petition still has to clear. You can read what is wrong with a filing "
    "before you ever stand up in front of a judge. Trust and estate filings "
    "from February 2007 onward are visible through the public portal too, so "
    "an executor working from out of town can often follow the case without "
    "making the drive at all.</p>"),
  ans=("Yes, you can usually sell an inherited Sacramento house before probate closes. It depends on the authority in the Letters: full authority needs a 15-day notice to heirs, limited authority needs a court hearing. Probate is heard at the Ridgeway courthouse, not downtown."),
  facts=("probate", "stock", "recorder"),
  narr_h="The pre&#8209;war estate house",
  narr=(
    "<p>The inherited house we are called about most in this county came in "
    "with the 1911 annexation: a bungalow in Land Park, Curtis Park, Tahoe "
    "Park or East Sacramento, owned outright for forty years, original "
    "everything. Those houses are lovely and they are old in specific ways. A "
    "raised foundation with a crawlspace nobody has been under since the "
    "Clinton administration. Knob and tube still live in a back bedroom. An "
    "original clay sewer lateral under a lawn with a seventy-year-old tree "
    "growing over it.</p>"
    "<p>Heirs get told to fix it up first. On a house you do not live in, "
    "managed from another city, in the middle of grief, that advice turns into "
    "a rewire, a lateral and a roof, a year of carrying costs, and a net that "
    "often lands close to what as-is money would have paid on the first day. "
    "We will show you both numbers and you are welcome to have a contractor "
    "you trust check ours. If listing is genuinely the better outcome for the "
    "estate, we would rather tell you that than win the deal.</p>"),
  faq=[
    ("Where is probate actually heard in Sacramento?",
     "<p>At the William R. Ridgeway Family Relations Courthouse on Power Inn Road, not the downtown courthouse. Records and the public kiosks are in Room 214, and you will need photo identification to view a file. Your attorney can e-file, and the court posts probate notes before the hearing so you can see what still needs clearing.</p>"),
    ("Can you buy before the probate is finished?",
     "<p>Often, yes. It turns on the authority the court granted the representative and on how title was held. With full authority under the Independent Administration of Estates Act the sale can usually proceed; with limited authority it may need court confirmation. That call belongs to the estate&rsquo;s attorney, not to a buyer. We fit either path.</p>"),
    ("The house is full and I live out of state. What do I have to do?",
     "<p>Very little. We buy contents in place as a matter of course: furniture, the garage, the paperwork, the forty years of it. Take the photographs and the few things that matter, by one trip or a shipping box, and leave the rest where it sits. Clearing it is our job, not yours.</p>")],
),

("sacramento-county", "sell-my-house-fast"): dict(
  h1="Sell a house as&#8209;is in Sacramento County.",
  title="Sell Your House Fast in Sacramento County | HARDT",
  desc="Sell as-is anywhere in Sacramento County: pre-war bungalows, Arden and Carmichael ranches, Elk Grove tract. One walkthrough, one honest number.",
  lede="One walkthrough, one number, and the repairs stay ours.",
  intro=(
    "<p>Sacramento County holds two quite different kinds of house, and they "
    "fail in different ways. The pre-war core, the bungalows and cottages of "
    "the central grid and the old annexed neighbourhoods, carries foundation, "
    "lateral and wiring questions. The post-war ring through Arden, "
    "Carmichael, Citrus Heights and North Highlands carries the mid-century "
    "set: original panels, galvanised supply lines, a roof at the end of its "
    "second life. Either way the owner is usually looking at three large "
    "repairs arriving in the same season.</p>"
    "<p>On a house of that age those are not three surprises. They are one "
    "surprise, and it turns up at inspection whoever the buyer is. We price "
    "that work the way a builder prices it, and we show you the arithmetic: "
    "the finished value, the renovation budget, the margin. If a contractor "
    "you trust tells you our repair number is high, we would genuinely rather "
    "hear it before closing than have you wonder afterwards.</p>"),
  ans=("You can sell a Sacramento house as-is without repairs, showings or commission. Condition changes the price, not whether a sale is possible. Transfer tax runs $3.85 per $1,000 inside city limits against $1.10 outside, so the city boundary matters more than most people expect."),
  facts=("stock", "killers", "dtt"),
  narr_h="What as&#8209;is actually means here",
  narr=(
    "<p>A half-fixed house is worth less than an honest one. A partly "
    "permitted addition or a kitchen somebody did themselves does not read as "
    "value on the open market; it reads as questions, and a financed buyer&rsquo;s "
    "lender asks them in writing. So when we say as-is we mean it "
    "structurally. An unpermitted garage conversion, a failing lateral, a "
    "panel an insurer has just declined to cover: priced in, and none of it "
    "yours to solve.</p>"
    "<p>There is one Sacramento-specific wrinkle worth naming, because it "
    "ends more conventional sales here than bad inspections do. Flood "
    "designation is set parcel by parcel, and a lender&rsquo;s flood determination "
    "can come back differently than the seller expected, late, with a buyer "
    "already attached. We do not need that answer before we commit. We price "
    "the house knowing the question exists.</p>"),
  faq=[
    ("How fast can you actually close?",
     "<p>About two weeks from the first call when title is clean, and the walkthrough usually happens within a few days. Liens, a probate, or an unresolved flood determination add time, but that is the paperwork moving, not us slowing down.</p>"),
    ("Do I pay transfer tax when I sell?",
     "<p>It depends which side of the city line the house sits on, and the gap is real. Countywide the documentary transfer tax is $0.55 per $500, which is $1.10 per thousand. Inside the City of Sacramento an additional city transfer tax of $2.75 per thousand applies on top, so $3.85 per thousand against $1.10 just outside. On a $450,000 house that is roughly $1,733 versus $495. Elk Grove, Citrus Heights, Rancho Cordova, Folsom and the unincorporated county add nothing. Who pays it is negotiable in the offer.</p>"),
    ("The house has an unpermitted addition. Is that a problem?",
     "<p>It is common and it is not a dealbreaker. It changes the number, because we price what it costs to legalise or remove it, but it does not stop the sale. Bring whatever paperwork exists and we will work out the rest.</p>")],
),

("sacramento-county", "stop-foreclosure"): dict(
  h1="Behind on payments in Sacramento County.",
  title="Facing Foreclosure in Sacramento County? | HARDT",
  desc="How California's foreclosure timeline runs in Sacramento County, what your options are at each stage, and straight answers with no pressure.",
  lede="There is usually more time than the letters suggest, and more than one way out of this.",
  intro=(
    "<p>A Notice of Default recorded against a Sacramento County house starts "
    "a clock written in state law, not one the servicer sets by mood. Three "
    "months before a Notice of Trustee&rsquo;s Sale can even be recorded, and at "
    "least twenty days after that before an auction. In practice the whole "
    "run is rarely under about a hundred and eleven days, and it is usually "
    "longer.</p>"
    "<p>What that clock is worth depends on equity, and in this county a "
    "homeowner in default very often still has real equity behind the "
    "arrears. That is the part the collection letters do not mention. This "
    "page explains what happens at each stage and what the options are. It is "
    "not foreclosure consulting, we do not charge for advice, and if the "
    "better answer for you is a listing or a reinstatement rather than "
    "selling to anybody, that is what we will tell you.</p>"),
  ans=("California forecloses out of court on most home loans, so the timeline runs from the date the Notice of Default was recorded with Sacramento County. Find that date first. Reinstating, a modification or a short sale may beat selling, and a HUD-approved counsellor advises free."),
  facts=("killers", "stock", "recorder"),
  narr_h="Where the time actually goes",
  narr=(
    "<p>The delay that catches Sacramento sellers at this stage is rarely the "
    "lender. It is title and insurability. If the house sits in the Natomas "
    "Basin or one of the other designated areas, a buyer&rsquo;s lender will want "
    "a flood determination, and if the parcel comes back requiring coverage "
    "the financing has to absorb it. On a clock that is already running, a "
    "sale that has to pause for that is a sale that can miss the sale "
    "date.</p>"
    "<p>We buy without financing, so there is no determination to wait on and "
    "no appraisal to satisfy. Right up until the auction actually takes "
    "place, a sale that pays the lender in escrow stops the process. It gets "
    "tight in the last fortnight and title has to move, which is the honest "
    "argument for starting the conversation early rather than in the final "
    "week.</p>"),
  faq=[
    ("Can I still sell after a Notice of Default is recorded?",
     "<p>Yes. A recorded NOD does not take the house or your right to sell it. Until the trustee&rsquo;s sale actually happens, a sale that pays the loan off through escrow ends the foreclosure. Earlier is easier, but late is not the same as impossible.</p>"),
    ("What if I owe more than the house is worth?",
     "<p>Then the honest route is probably a short sale, where the lender agrees to take less than the balance, and that is a conversation for the lender and a HUD-approved counsellor or an agent who does them regularly, not mainly for a cash buyer. It is the less common case in this county, but when it is yours we will say so rather than spend your clock.</p>"),
    ("Will talking to you cost me anything or commit me?",
     "<p>No. There is no fee, no agreement to sign to get a number, and no obligation after you have one. We buy as a principal for our own account; we are not foreclosure consultants and we do not take a payment to advise you.</p>")],
),

("sacramento-county", "sell-rental-property"): dict(
  h1="Selling a tenant&#8209;occupied rental in Sacramento County.",
  title="Sell a Rental Property in Sacramento County | HARDT",
  desc="Sell a tenant-occupied Sacramento rental without an eviction, a turnover or a vacancy. The tenancy transfers at close on its existing terms.",
  lede="Nobody has to move for this sale to happen.",
  intro=(
    "<p>Most landlords who call us about a Sacramento rental are not trying "
    "to get rid of a tenant. They are trying to get out of being a landlord, "
    "and they have been told the house has to be empty and presentable before "
    "it can be sold. It does not. We buy with the tenancy in place, on "
    "whatever terms it already runs, and the tenant keeps living there "
    "through the sale and after it.</p>"
    "<p>That matters more here than it used to. Statewide just-cause rules "
    "apply to most older rentals, and the City of Sacramento layers its own "
    "tenant protections on top, including relocation assistance on no-fault "
    "terminations. Selling with the tenant in place sidesteps the no-fault "
    "question completely, which is a large part of why those calls come.</p>"),
  ans=("You can sell a tenant-occupied Sacramento rental without evicting anyone. The tenancy transfers with the property. Sacramento City Code chapter 5.156 adds just-cause protection after 12 months for most pre-1995 multi-unit buildings, on top of state law."),
  facts=("stock", "killers", "dtt"),
  narr_h="The tired rental, honestly priced",
  narr=(
    "<p>Rentals in this county are frequently the post-war ranch stock of "
    "Arden, North Highlands, Rancho Cordova and the central grid, and they "
    "frequently carry a decade of deferred maintenance that a tenancy made "
    "easy to postpone. We are not going to ask you to fix that between "
    "tenancies. We read it into the price plainly and take it on.</p>"
    "<p>We also do not need the house staged, emptied or shown on weekends. "
    "One walkthrough, arranged at a time that respects the tenant&rsquo;s notice "
    "rights, is enough for us to price it. Section 8 is no obstacle either: "
    "the housing authority relationship runs with the property, and we have "
    "carried vouchers through closing without disturbing anyone.</p>"),
  faq=[
    ("Does my tenant have to move out before closing?",
     "<p>No. That is the point of selling to us. The tenancy transfers with the property on its existing terms, the deposit transfers with it, and the tenant simply gets a new owner and new payment instructions. No notice, no eviction, no vacancy.</p>"),
    ("What if the tenant is behind on rent, or the lease is a handshake?",
     "<p>Both are common and neither stops the sale. Tell us what the arrangement actually is rather than what it is supposed to be, and we price from the truth. Arrears are our problem after closing, not a reason to retrade.</p>"),
    ("Do I need to give notice or disclose the sale to my tenant?",
     "<p>You will need to give proper notice to enter for the walkthrough, and after closing the tenant has to be told who owns it and where the rent goes. Beyond that, selling an occupied rental is ordinary. We will coordinate the handover so the tenant hears it clearly and once.</p>")],
),

# ═══════════════════════════════════ SAN JOAQUIN ═══════════════════════════════════

("san-joaquin-county", "inherited-house"): dict(
  h1="An inherited house in San Joaquin County.",
  title="Sell an Inherited House in San Joaquin County | HARDT",
  desc="Stockton's probate court is openly backlogged on e-filing. We buy inherited houses as-is, contents included, and work to the court's calendar.",
  lede="The court will tell you plainly that it is behind. Knowing that early is worth more than being reassured.",
  intro=(
    "<p>San Joaquin hears probate in Stockton, on East Weber Avenue, and the "
    "court is unusually honest about its own position. Its probate page "
    "currently warns of a significant backlog in probate e-filing, asks that "
    "anything with a court date inside thirty days be filed in person instead "
    "of through the portal, and asks people not to call to chase a pending "
    "e-filing.</p>"
    "<p>For an executor that is genuinely useful information rather than bad "
    "news. It tells you the calendar is the real constraint, and that a "
    "petition dropped into the portal three weeks before a hearing may simply "
    "not be reached in time. It also tells you to build the sale around the "
    "court rather than around a buyer&rsquo;s deadline. The court does publish "
    "probate notes and tentative rulings ahead of the date, so you can see "
    "where a petition stands before you appear.</p>"),
  ans=("San Joaquin probate is heard in Stockton on East Weber Avenue, and the court states openly that it is carrying an e-filing backlog. It asks that anything with a hearing inside 30 days be filed in person. Selling before probate closes is usually possible with the right authority."),
  facts=("probate", "recorder", "stock"),
  narr_h="The old Stockton estate house",
  narr=(
    "<p>Central and downtown Stockton holds some of the oldest housing in the "
    "valley: Victorians, Craftsman bungalows and early cottages, most of them "
    "from the first four decades of the last century. An estate house here is "
    "usually in that group, and condition runs the full range street by "
    "street, which is exactly why a formula cannot price it and why out-of-"
    "town buyers get it wrong in both directions.</p>"
    "<p>There is a paperwork trap worth knowing about too, because it stalls "
    "more self-filed deeds in this county than anything else. The transfer "
    "tax declaration has to be written into the body of the deed and signed "
    "by the grantor, and it has to name the city or say unincorporated. If "
    "you are claiming an exemption, and most transfers out of an estate are "
    "exempt, the exemption code has to appear on the face of the document "
    "with an affidavit handed in at the counter. Recorder staff are not "
    "permitted to tell you which exemption applies. A title company does this "
    "in its sleep; a grieving family filing by hand often does not.</p>"),
  faq=[
    ("How long does probate take here?",
     "<p>Longer than the statute suggests, and the court says so itself: it is carrying a significant e-filing backlog and asks that filings with a hearing inside thirty days be brought in person. Plan in months. Probate notes and tentative rulings are published ahead of hearings, so your attorney can see what needs clearing before the date.</p>"),
    ("Can you buy before the probate closes?",
     "<p>Frequently, yes, depending on the authority the court gave the representative and how title was held. Full authority usually allows the sale to proceed; limited authority may require court confirmation. Your probate attorney makes that determination and we work to whichever answer comes back.</p>"),
    ("The house is full of forty years of belongings. Do I have to clear it?",
     "<p>No. We buy contents in place, routinely. Take what matters to you and leave everything else, including the garage and the paperwork. Emptying the house is the part families dread most and it is the part we take on.</p>")],
),

("san-joaquin-county", "sell-my-house-fast"): dict(
  h1="Sell a house as&#8209;is in San Joaquin County.",
  title="Sell Your House Fast in San Joaquin County | HARDT",
  desc="Sell as-is anywhere in San Joaquin County: old Stockton cottages, north Stockton ranches, Lodi, Tracy and Manteca. One walkthrough, one number.",
  lede="We price the street the house is actually on, not the county average.",
  intro=(
    "<p>This county is really several markets wearing one name. Central "
    "Stockton is pre-war housing where condition changes block to block. The "
    "1950s through 1970s rings, Lincoln Village, Quail Lakes and north "
    "Stockton, are ranch stock with the usual mid-century systems behind the "
    "walls. Lodi mixes genuinely old in-town housing with much newer edges. "
    "Tracy, Mountain House, Lathrop and Manteca are largely newer commuter "
    "tract that fails in entirely different ways.</p>"
    "<p>An average price for San Joaquin County is close to meaningless "
    "across that spread, which is why a lot of out-of-area cash offers here "
    "are either insulting or quietly withdrawn after inspection. We price "
    "from the street, show the arithmetic behind the number, and hold it. If "
    "a contractor you trust says our repair figure is inflated, tell us "
    "before closing rather than wondering afterwards.</p>"),
  ans=("You can sell a Stockton or Lodi house as-is, including unpermitted work and deferred maintenance. Water is the local variable: Delta levee designation drives insurability and peat ground moves foundations, both of which end conventional sales more often than condition does."),
  facts=("stock", "killers", "dtt"),
  narr_h="What as&#8209;is actually means here",
  narr=(
    "<p>When we say as-is we mean it structurally, not cosmetically. A "
    "foundation that has moved, a roof past its second life, original "
    "galvanised supply, a panel an insurer has declined: all priced in, none "
    "of it yours to fix. A half-finished repair is usually worth less than no "
    "repair at all on the open market, because it converts into questions a "
    "financed buyer&rsquo;s lender puts in writing.</p>"
    "<p>The county-specific one is water. Much of San Joaquin sits behind "
    "Delta levees, and flood designation drives both insurability and what a "
    "lender will agree to, so two houses a mile apart can get very different "
    "answers. On the Delta margins, peat soils settle, and a foundation that "
    "has moved with the ground is the sort of repair a retail buyer&rsquo;s lender "
    "wants solved before closing rather than after. We do not need those "
    "answers in hand before we commit.</p>"),
  faq=[
    ("How fast can you close?",
     "<p>Roughly two weeks from the first call when title is clean, with the walkthrough in the first few days. A lien, a probate or an unresolved septic or flood question adds time, but that is paperwork moving rather than us stalling.</p>"),
    ("Do I pay transfer tax when I sell?",
     "<p>The county documentary transfer tax is $0.55 per $500 on anything over $100, computed net of liens already of record, which is $1.10 per thousand. Stockton adds a small city tax of its own, $0.275 per $500, so a Stockton sale runs about $1.65 per thousand and the rest of the county $1.10. One note, because an old figure still circulates: Stockton is sometimes quoted at $3.00 per thousand. That was a charter ordinance that has since been replaced.</p>"),
    ("The house is on a well and septic. Will you still buy it?",
     "<p>Yes. Out in the unincorporated and ag-adjacent parts of the county that is normal, and it is one of the main reasons conventional sales here fall through, because a lender wants the system certified and sometimes it cannot be. We price the condition and the permit history as they are and take the risk on ourselves.</p>")],
),

("san-joaquin-county", "stop-foreclosure"): dict(
  h1="Behind on payments in San Joaquin County.",
  title="Facing Foreclosure in San Joaquin County? | HARDT",
  desc="How California's foreclosure timeline runs in San Joaquin County, what your options are at each stage, and straight answers with no pressure.",
  lede="The letters are designed to feel final. The calendar underneath them usually is not.",
  intro=(
    "<p>Foreclosure in California runs on a statutory clock rather than the "
    "servicer&rsquo;s discretion. A recorded Notice of Default opens a three-month "
    "window in which the loan can be reinstated. Only after that can a Notice "
    "of Trustee&rsquo;s Sale be recorded, and the auction itself comes no sooner "
    "than twenty days later. About a hundred and eleven days at the absolute "
    "minimum, and in practice usually more.</p>"
    "<p>This page sets out what happens at each stage and what the real "
    "options are, including the ones that do not involve selling to us. We "
    "are not foreclosure consultants, we do not charge for a conversation, "
    "and if reinstating or listing is the better outcome for you we will say "
    "so. Nothing on this page is legal or financial advice.</p>"),
  ans=("The San Joaquin County foreclosure timeline runs from the recording date of the Notice of Default, not from the letters you have been receiving. Confirm that date before deciding anything. Selling is one option among reinstatement, modification and short sale."),
  facts=("killers", "stock", "recorder"),
  narr_h="Where the time actually goes",
  narr=(
    "<p>At this stage the thing that most often costs a San Joaquin seller "
    "their remaining weeks is not the lender. It is a conventional buyer "
    "whose financing runs into the county&rsquo;s standing questions: a flood "
    "designation behind a Delta levee, a septic system that will not certify, "
    "a foundation that has settled on peat ground. Each of those sends an "
    "underwriter back for more, and an escrow that pauses while the trustee&rsquo;s "
    "sale date keeps coming is the worst position to be in.</p>"
    "<p>Because we buy for our own account without financing, there is no "
    "appraisal and no determination to wait on. A sale that pays the lender "
    "through escrow stops the foreclosure right up until the auction "
    "actually happens. It gets genuinely tight in the final two weeks, which "
    "is the honest reason to make the call early rather than at the end.</p>"),
  faq=[
    ("Can I still sell after a Notice of Default?",
     "<p>Yes. The NOD does not take the house or your right to sell. Until the trustee&rsquo;s sale takes place, paying the loan off through escrow ends the process. Sooner is easier, but late is not the same as too late.</p>"),
    ("What happens if it goes to auction anyway?",
     "<p>Even then state law gives eligible owner-occupant bidders and tenants a window after the auction to match or beat the winning bid on properties of one to four units. It is a narrow path and it is worth asking a lawyer about rather than relying on, but it exists.</p>"),
    ("Does talking to you obligate me to anything?",
     "<p>No. No fee, nothing to sign to get a number, no obligation once you have one. If the better answer is a reinstatement, a loan modification or a listing, we will tell you that and you will not hear from us again unless you call.</p>")],
),

("san-joaquin-county", "sell-rental-property"): dict(
  h1="Selling a tenant&#8209;occupied rental in San Joaquin County.",
  title="Sell a Rental Property in San Joaquin County | HARDT",
  desc="Sell a tenant-occupied Stockton or Lodi rental with no eviction and no vacancy. The tenancy and the deposit transfer at close, on existing terms.",
  lede="Nobody has to move for this sale to happen.",
  intro=(
    "<p>The landlords who call us here are usually not trying to remove a "
    "tenant. They are trying to stop being a landlord, often after years of "
    "it, and somebody has told them the house needs to be empty and tidy "
    "before anyone will buy it. That is not true. We buy with the tenancy in "
    "place, on the terms it already runs, and the tenant stays through the "
    "sale and afterwards.</p>"
    "<p>State just-cause and rent-cap law is the operative layer for most "
    "older rentals in this county, and neither Stockton nor Lodi adds a local "
    "ordinance on top of it. A good share of the rental stock here is Section "
    "8, and that is not an obstacle: the housing authority relationship runs "
    "with the property, and we have carried vouchers through closing without "
    "disturbing a tenancy.</p>"),
  ans=("A tenant-occupied rental in Stockton, Lodi or Tracy can be sold with the tenancy intact and no eviction. State law AB 1482 is the framework; San Joaquin cities do not add their own rent ordinances on top of it."),
  facts=("stock", "killers", "dtt"),
  narr_h="The long&#8209;held rental",
  narr=(
    "<p>A lot of the rentals we are shown in this county have been held for "
    "twenty years or more, often in central Stockton or the north Stockton "
    "ranch tracts, and they carry the maintenance a long tenancy makes easy "
    "to defer. We are not going to ask you to catch that up between tenants "
    "or to make the house presentable for weekend showings. We read the "
    "condition into the price and take it from there.</p>"
    "<p>One walkthrough, arranged with proper notice and at a time that "
    "respects the tenant, is enough for us to price the property. If the "
    "paperwork is thin, a lease that ran out years ago and became a monthly "
    "arrangement, a deposit nobody can document, that is ordinary and we work "
    "with what actually exists rather than what should.</p>"),
  faq=[
    ("Does the tenant have to leave before closing?",
     "<p>No. The tenancy transfers with the property on its existing terms, the deposit transfers with it, and the tenant gets a new owner and new payment details. No notice to vacate, no eviction, no vacancy in between.</p>"),
    ("The tenant is behind, or there is no written lease. Does that kill it?",
     "<p>Neither does. Tell us the real arrangement instead of the official one and we price from that. Arrears become our problem after closing, not a reason to come back and renegotiate.</p>"),
    ("What about a Section 8 tenancy?",
     "<p>No problem at all. The housing authority contract runs with the property and we take it over at close. The tenant keeps the voucher, the home and the terms. We handle the paperwork with the authority.</p>")],
),

# ══════════════════════════════════ KERN ══════════════════════════════════

("kern-county", "sell-my-house-fast"): dict(
  h1="Sell a house as&#8209;is in Kern County.",
  title="Sell Your House Fast in Kern County, CA | HARDT",
  desc="Sell as-is in Bakersfield, Shafter, Wasco, Tehachapi or Ridgecrest. We've renovated here for years. Honest numbers in a market where math is tight.",
  lede="We&rsquo;ve renovated more houses in Kern than anywhere else. The offers here come with a builder&rsquo;s local math, not a formula&rsquo;s.",
  intro=(
    "<p>Kern is where much of our renovation track record actually lives: "
    "in Bakersfield and the towns around it. That matters "
    "to a seller for one reason: our repair numbers here aren&rsquo;t estimates "
    "from a spreadsheet, they&rsquo;re last quarter&rsquo;s invoices. When the margin "
    "between as-is and after-repair is as tight as Kern&rsquo;s, a buyer who&rsquo;s "
    "guessing either lowballs you to stay safe or renegotiates when the "
    "guess breaks. We don&rsquo;t need to do either.</p>"
    "<p>The stock we buy most is Bakersfield&rsquo;s 1950s&ndash;70s core: same "
    "mid-century systems story as the capital region, at a price point where "
    "every repair dollar shows in the outcome.</p>"),
  ans=("Bakersfield and the Kern towns sell as-is without repairs or showings. Prices here are lower than the capital region, which changes the arithmetic: a full renovation that pencils in Sacramento may not pencil in Wasco, and that shows up honestly in the number."),
  facts=("stock", "killers", "recorder"),
  narr_h="Tight math, stated out loud",
  narr=(
    "<p>Here&rsquo;s the honest version of Kern economics: a renovation that "
    "pencils easily in Sacramento can fail to pencil in Wasco, because "
    "the finished value ceiling is lower while the cost of a roof is not. "
    "That&rsquo;s why some Kern &ldquo;fixer&rdquo; listings sit for months: the math "
    "doesn&rsquo;t work at the asking price, and everyone who runs it walks. "
    "When we make an offer, the math that made it work is on the table: "
    "finished value from real local comps, work budget from our own subs, "
    "margin stated. If the numbers say the better move is listing it "
    "as-is with an agent instead, that&rsquo;s what we&rsquo;ll tell you.</p>"
    "<p>Mechanics note: Kern records at the counter and by mail. The "
    "title company handles closing day fine, but paperwork you record "
    "yourself takes weeks to come back, so we build that into any "
    "pre-sale title cleanup.</p>"),
  faq=[
    ("Why is your offer different from the we-buy-houses postcards I get?",
     "<p>Mostly because it comes with its arithmetic attached. We renovate in Kern constantly, so the repair budget is real, the comps are real, and the margin is stated, and we don&rsquo;t assign the contract to a stranger, so the name on the offer is the name at closing.</p>"),
    ("My house in Ridgecrest is a long way from anywhere. Do you actually come out?",
     "<p>Yes. We batch Kern trips and Ridgecrest is on the route. Tell us your timing; the walkthrough happens in person, and usually lands within the week.</p>"),
    ("What&rsquo;s the transfer tax situation here?",
     "<p>$0.55 per $500 with no city add-ons, but Kern calculates it on the price or the unencumbered assessed value, whichever is greater, which is unusual and occasionally surprises below-market transfers. On a normal sale to us, the price governs and the offer states who pays it.</p>")],
),

("kern-county", "inherited-house"): dict(
  h1="An inherited house in Kern County.",
  title="Sell an Inherited House in Kern County, CA | HARDT",
  desc="Kern probate files at the Juvenile Justice Center in Bakersfield, and heirs often live hours away. We buy estate houses as-is, contents and all.",
  lede="Kern estates usually come with distance: heirs up the valley or out of state, a house in Bakersfield, and a court system nobody knows.",
  intro=(
    "<p>Kern probate starts somewhere nobody guesses: the Juvenile Justice "
    "Center on College Avenue in Bakersfield. That&rsquo;s simply where the "
    "probate division sits. The court runs a dedicated examiner line and "
    "hears remote appearances in its probate department, which matters "
    "because the Kern executor who actually lives in Kern is the "
    "exception. Parents settled here for work decades ago; the heirs "
    "live everywhere else.</p>"
    "<p>That distance is the real burden we remove. The house doesn&rsquo;t "
    "need emptying, checking on, or a local cousin managing keys. We "
    "carry it as it stands, on the court&rsquo;s timeline, while you handle "
    "the estate from wherever you are.</p>"),
  ans=("Kern probate is heard at the Juvenile Justice Center on College Avenue in Bakersfield, which is not the courthouse most people expect. An inherited Kern house can usually be sold before the estate closes, depending on the authority the Letters grant."),
  facts=("probate", "recorder", "stock"),
  narr_h="Settling an estate from three hundred miles away",
  narr=(
    "<p>The recurring Kern estate: a paid-off ranch house in east or "
    "central Bakersfield, original systems, full of a life, and four "
    "heirs on three time zones. The listing route means someone flies in "
    "to empty it, someone manages a renovation by phone, and the house "
    "sits vacant (uninsured vacancies get expensive) while the market "
    "decides. The as-is route means one video call, one walkthrough we "
    "handle, and proceeds split by the estate&rsquo;s math rather than eaten "
    "by its logistics.</p>"
    "<p>Paper timing is the one local trap: affidavits and deeds the "
    "family records themselves come back from Kern&rsquo;s counter in weeks, "
    "not days. Anything title needs recorded, we route through the title "
    "company&rsquo;s channel instead: same county, professional lane, no "
    "lost month.</p>"),
  faq=[
    ("Nobody in the family lives in Kern anymore. How does the sale work practically?",
     "<p>Remotely, almost entirely. The court hears appearances remotely in its probate department, escrow signs by mobile notary wherever each heir lives, and the house itself is our problem from walkthrough onward. Most Kern estates we buy close without a single family trip.</p>"),
    ("The house has been empty for a year. Is that an issue?",
     "<p>It&rsquo;s a common one. Vacancy is hard on houses and insurance. It doesn&rsquo;t change our interest; it usually strengthens the case for selling as-is soon rather than after another winter. We price what the vacancy has done honestly.</p>"),
    ("Is there oil or mineral rights weirdness on Kern titles?",
     "<p>Often, and it&rsquo;s usually fine: mineral rights were severed from the surface on much of the county long ago. It&rsquo;s a title-report line we know how to read, not a crisis. It rarely affects a residential sale, and we&rsquo;ll flag it plainly if your title carries anything unusual.</p>")],
),

("kern-county", "stop-foreclosure"): dict(
  h1="Behind on payments in Kern County.",
  title="Facing Foreclosure in Kern County, CA? | HARDT",
  desc="California's foreclosure timeline in Kern County, what the recorded notices actually mean, and every option stated plainly, with no pressure.",
  lede="Same California clock, smaller-town pressure. The recorded dates are the truth; the phone calls are just noise around them.",
  intro=(
    "<p>The statutory timeline doesn&rsquo;t change at the county line: a "
    "recorded Notice of Default opens three months to reinstate, a sale "
    "needs at least twenty days&rsquo; notice after that, and the practical "
    "minimum is around 111 days with most cases running longer. What "
    "changes in Kern is the surroundings: lower balances, thinner "
    "margins for error, and, in the smaller towns especially, a "
    "default that everyone on the street seems to know about before "
    "you&rsquo;ve decided anything.</p>"
    "<p>Decide from the record, not the neighbours. Reinstatement, "
    "lender workout, HUD-counselled plan, controlled sale: the full "
    "menu applies here, and the earlier weeks buy more than the later "
    "ones.</p>"),
  ans=("A Kern County trustee sale runs on statutory timelines that start when the Notice of Default is recorded. Establish that date before acting on any letter. Reinstatement, modification and short sale are all live options, and free HUD-approved counselling exists to weigh them."),
  facts=("recorder", "stock", "dtt"),
  narr_h="Where the equity math lands here",
  narr=(
    "<p>Kern defaults split into two stories. Houses held for decades, "
    "common in Bakersfield&rsquo;s older core, often carry more equity than "
    "their owners assume, and that equity survives a controlled sale far "
    "better than an auction, where bidders discount hard for a market "
    "they know is unforgiving. Recent purchases carry less cushion, and "
    "for those the honest first stop is the lender and a HUD counsellor, "
    "not a buyer. We&rsquo;ll say exactly that when it&rsquo;s true.</p>"
    "<p>Confirming where you stand is mechanical: the NOD and any sale "
    "notice are recorded at Truxtun Avenue and we&rsquo;ll pull what&rsquo;s "
    "actually filed, free. One Kern-specific caution: in a county where "
    "recording your own paperwork takes weeks, last-minute title "
    "manoeuvres are even worse ideas than usual. The lawful, boring "
    "options are the ones that work.</p>"),
  faq=[
    ("Everyone from the courthouse steps list is calling me. Are you one of them?",
     "<p>We see the same public record everyone sees. That&rsquo;s how the system works, but we&rsquo;re not a call centre and there&rsquo;s no script. You&rsquo;d talk to us, once, and if what you need is a counsellor or your lender&rsquo;s workout department, that&rsquo;s the advice you&rsquo;ll get.</p>"),
    ("Can I sell with a sale date three weeks out?",
     "<p>It&rsquo;s tight but it&rsquo;s been done: cash, a motivated escrow, and clean-enough title are the requirements, and the payoff must reach the trustee before the auction. Call before it&rsquo;s three weeks if you possibly can; every extra week widens your options.</p>"),
    ("Will you charge me anything to figure out my options?",
     "<p>Nothing, ever. California heavily regulates charging homeowners in foreclosure for help, and we&rsquo;re not in that business. We buy houses as a principal. The options conversation is free, and a HUD-approved counsellor is a free, no-stake second opinion we&rsquo;ll actively point you to.</p>")],
  legal=True,
),

("kern-county", "sell-rental-property"): dict(
  h1="Done being a landlord in Kern County.",
  title="Sell a Rental With Tenants in Kern County | HARDT",
  desc="Sell a tenant-occupied Kern County rental as-is: Section 8, month-to-month, or long-vacant between tenants. The tenancy transfers at closing.",
  lede="Kern rentals earn steadily and age quietly. When you&rsquo;re done, the tenancy can transfer with the deed, voucher, deposit and all.",
  intro=(
    "<p>Kern&rsquo;s rental economics attracted a generation of landlords: "
    "prices low enough to buy in cash, rents steady, Section 8 demand "
    "constant. The same economics complicate the exit: the pool of local "
    "buyers for an occupied older rental is thin, financed investors are "
    "rate-shy, and the &ldquo;empty it and list&rdquo; route spends money a Kern "
    "resale price struggles to return.</p>"
    "<p>We&rsquo;re the buyer that pool is missing. The tenancy (lease terms, "
    "deposit, the housing-authority contract if there is one) transfers "
    "through escrow intact, the tenant keeps their home with a landlord "
    "who fixes things, and you exit at a number whose math you&rsquo;ve seen.</p>"),
  ans=("Kern rentals sell occupied, Section 8 included, with the housing authority relationship transferring to the new owner. State law AB 1482 governs; Bakersfield adds no city ordinance of its own."),
  facts=("stock", "recorder", "dtt"),
  narr_h="Out-of-town owner, local building",
  narr=(
    "<p>A striking share of Kern rentals belong to owners who&rsquo;ve never "
    "lived in Kern: bought for the yield from somewhere else, managed "
    "by phone ever since. If that&rsquo;s you, the sale can stay remote: one "
    "noticed walkthrough that we handle with the tenant directly, "
    "documents by mobile notary, proceeds by wire. The management "
    "relationship, if there&rsquo;s a local property manager, winds down on "
    "your schedule rather than being needed for the sale.</p>"
    "<p>Condition-wise we assume Kern&rsquo;s eras honestly: 1950s&ndash;70s core "
    "stock means the mid-century systems bill sooner or later, and long "
    "tenancies mean later has usually arrived. It&rsquo;s in the number from "
    "the start, which is why the number doesn&rsquo;t move after the "
    "walkthrough.</p>"),
  faq=[
    ("My tenant has been there eleven years and pays under market. Does that tank the price?",
     "<p>It shapes it honestly rather than tanks it. We underwrite the actual rent, not a fantasy rent, and a long, stable tenancy is worth something real to a buyer who intends to keep the building running. What we won&rsquo;t do is price it assuming a displacement we have no intention of causing.</p>"),
    ("The housing authority inspection is due next month. Sell before or after?",
     "<p>Either works: the contract and inspection cycle transfer with ownership, and we&rsquo;ve taken buildings mid-cycle. If the inspection is likely to write up deferred items, selling before simply means those items are ours to cure, which is rather the point.</p>"),
    ("It&rsquo;s vacant between tenants and I don&rsquo;t want to re-let. Still interested?",
     "<p>Yes: a vacant Kern rental is carrying insurance and utilities against no income, which is its own clock. We can move at vacancy speed: walkthrough this week, close in about two.</p>")],
),

# ═══════════════════════════════════ FRESNO ═══════════════════════════════════

("fresno-county", "inherited-house"): dict(
  h1="An inherited house in Fresno County.",
  title="Sell an Inherited House in Fresno County | HARDT",
  desc="Probate is heard at the B.F. Sisk Courthouse and the clerk's counter shuts at three. We buy inherited Fresno houses as-is, contents and all.",
  lede="The court tells you what is wrong with your petition before the hearing. Almost nobody reads it in time.",
  intro=("<p>Fresno hears probate at the B.F. Sisk Courthouse on O Street, third floor, and filing the "
         "petition with the Probate Clerk is what starts the proceeding. Two things about that counter "
         "are worth knowing before you drive down. It keeps shorter hours than the building around it, "
         "Monday to Thursday until three and Friday only until noon, so a late-afternoon trip is a "
         "wasted one. And a Probate Examiner reads every petition before it reaches the judge.</p>"
         "<p>That examiner publishes notes. If your petition has a defect, those notes say so, by name, "
         "before the hearing rather than at it. An executor who finds them in time cures the problem "
         "with a declaration or an amendment and keeps the date. One who does not turns up to be "
         "continued, and a continuance on a probate calendar is rarely a short one.</p>"),
  ans=("Fresno probate is heard at the B.F. Sisk Courthouse, 1130 O Street, third floor. The probate clerk's counter closes at 3pm and at noon on Friday. A Probate Examiner publishes notes listing any defect in your petition before the hearing, and those defects must be cured by filing, not by email."),
  facts=("probate", "recorder", "dtt"),
  narr_h="Why the 1981 line matters to an estate",
  narr=("<p>Fresno County has been recording documents since 1856, but the searchable index only "
        "reaches back to the first of January 1981. Everything before that exists as scanned images of "
        "the original bound books, with no search of any kind. You find a 1963 deed the way a clerk "
        "found it in 1963: by working out which volume it ought to be in and turning pages.</p>"
        "<p>This lands on estates harder than on anybody else, because an estate is precisely the "
        "situation where somebody needs a document from decades ago. A parent bought in 1971. A "
        "quitclaim went between siblings in 1978. An old deed of trust was paid off but nobody is "
        "certain it was ever reconveyed. In a county with a deep digital index those are an "
        "afternoon&rsquo;s work. Here they can take a week, and the week tends to arrive at the exact "
        "point everyone assumed the sale was nearly done.</p>"
        "<p>We budget for that rather than being surprised by it, and where a chain is genuinely "
        "tangled we would rather the estate&rsquo;s attorney and the title officer sort it properly than "
        "paper over it. A title problem buried at closing is a title problem that comes back.</p>"),
  faq=[("How long does probate take in Fresno?",
        "<p>The statutory shape is the same as anywhere in California, and the calendar decides the "
        "rest. What you can control is not being continued: read the Probate Examiner Notes for your "
        "matter as soon as they appear and cure anything listed by filing a declaration, amendment or "
        "supplement. The court is explicit that an email or a fax to the examiner cures nothing, which "
        "is a mistake people make in good faith and pay for with another hearing date.</p>"),
       ("Can we sell before the probate is finished?",
        "<p>Often, yes. It turns on the authority the court granted the personal representative and on "
        "how title was held. With full authority a sale typically proceeds after a Notice of Proposed "
        "Action given at least fifteen days ahead; with limited authority it goes to a confirmation "
        "hearing where it can be overbid. Ask the estate&rsquo;s attorney which the Letters give, and we "
        "will work to whatever that requires. Our "
        "<a href=\"/resources/full-vs-limited-authority/\">guide to the two authorities</a> shows how "
        "to read it.</p>"),
       ("The house still has everything in it. Is that a problem?",
        "<p>No, and it is the most common version of this. We buy contents in place. Take the "
        "photographs and the few things that matter to your family, and leave the furniture, the "
        "garage, the shed and the paperwork where they sit. For an executor handling a Fresno estate "
        "from out of state, that is usually the difference between several flights and one.</p>")]),

("fresno-county", "sell-my-house-fast"): dict(
  h1="Sell a Fresno house as-is, in any condition.",
  title="Sell Your House Fast As-Is in Fresno County | HARDT",
  desc="Tower District bungalow, post-war tract, or a county parcel on a well. We price Fresno houses as they stand, with the repair math shown.",
  lede="Three building eras, one city name, and three completely different repair bills.",
  intro=("<p>Pricing a Fresno house means first working out which Fresno it is in. The pre-war core "
         "around the Tower District and Huntington Boulevard is bungalows and period revival from the "
         "era of the 1939 Tower Theatre and earlier: lath and plaster, original galvanised supply "
         "lines, foundations that have settled, and wiring that six owners have each added to.</p>"
         "<p>North and east of that the post-war tract runs for miles, and its trouble is mechanical "
         "rather than structural &mdash; original sewer laterals, cooling at the end of its life, a "
         "particular late-sixties window of aluminium branch wiring. Then Clovis and north Fresno, "
         "newer and generally sound. Out in the county, Sanger, Reedley, Selma, Kingsburg, Kerman and "
         "the west-side towns are their own markets again, frequently on well and septic.</p>"),
  ans=("A Fresno house sells as-is in any condition, including unpermitted garage conversions that would stop a financed buyer. Which of the city's three building eras it belongs to decides the repair bill: pre-war Tower District, post-war tract, or newer Clovis and north Fresno."),
  facts=("stock", "killers", "dtt"),
  narr_h="What a valley summer finds out",
  narr=("<p>Heat is the honest inspector in this county. A house with failing cooling, thin insulation "
        "or a roof at the end of its life can look perfectly reasonable in February and be close to "
        "uninhabitable by late July. If a house has sat empty through a Fresno summer, assume the "
        "cooling needs attention and assume anything with a seal in it has worked harder than the "
        "calendar suggests.</p>"
        "<p>Then there is the paperwork version of the same problem. Converted garages and added-on "
        "rooms are everywhere here and a good number never saw a permit. That does not stop us buying "
        "and it barely moves our number, because we are pricing the work rather than the file. It very "
        "much stops a financed buyer, whose appraiser will not count unpermitted square footage and "
        "whose lender will not finance around it.</p>"
        "<p>On a county parcel the first question is water. The subbasins beneath Fresno County are "
        "critically overdrafted, and a domestic well producing poorly, or already deepened once, is a "
        "financing problem and a habitability problem at the same time. We would rather test it and "
        "price it honestly than discover it in escrow.</p>"),
  faq=[("The house needs more work than it is worth. Will you still look?",
        "<p>Yes, and that is a large share of what we buy. Condition changes the number rather than our "
        "interest. The only genuine disqualifiers are on our "
        "<a href=\"/what-we-buy/\">what we buy</a> page, and none of them are about condition.</p>"),
       ("There is a garage conversion with no permit. Does that kill it?",
        "<p>Not with us. We buy it as it stands and the permit question becomes ours. It is worth "
        "understanding that this is exactly where conventional Fresno sales fall apart, because an "
        "appraiser will not count unpermitted square footage and a lender will not finance around it. "
        "If an agent has told you the conversion must be legalised before you can sell, that is true "
        "of a financed sale and not of ours.</p>"),
       ("How do you work out the number?",
        "<p>We show you. Finished value for that specific part of Fresno, the cost of the work at "
        "subcontractor pricing, the cost of holding and reselling, and the margin. If the repair figure "
        "looks high, have a contractor check it &mdash; we would rather you did. The "
        "<a href=\"/resources/cash-offer-vs-listing/\">offer-versus-listing calculator</a> puts it next "
        "to what a listing would net after commission, repairs and carrying.</p>")]),

("fresno-county", "stop-foreclosure"): dict(
  h1="A Notice of Default in Fresno County.",
  title="Facing Foreclosure in Fresno County, California | HARDT",
  desc="How California's trustee-sale timeline runs in Fresno, what gets recorded when, and every option open to you, including those that are not selling.",
  lede="The letters will tell you it is urgent. The statute will tell you how much time there actually is.",
  intro=("<p>Almost everyone in this position has a stack of mail designed to make them move quickly "
         "and very little that explains the process. California forecloses out of court on most "
         "residential loans, which means the steps and the waiting periods are set by statute rather "
         "than by how motivated anybody happens to be.</p>"
         "<p>So the first useful thing is not an offer. It is establishing exactly what has been "
         "recorded against your property in Fresno County and on what date, because that fixes where "
         "you sit on the timeline and how much room is left. Everything else &mdash; reinstating, a "
         "modification, a short sale, selling, or deciding to let it go &mdash; follows from that.</p>"),
  ans=("In Fresno County you can confirm your own position for free. The recorder's self-service index covers documents recorded from 1 January 1981 onward, searchable by name and date, so a Notice of Default against your property appears there with the date the statutory clock runs from."),
  facts=("killers", "recorder", "dtt"),
  narr_h="Working out where you actually are",
  narr=("<p>What has been recorded is public record, and Fresno&rsquo;s self-service index covers anything "
        "from 1981 onward by grantor, grantee, date and document type. A Notice of Default or a Notice "
        "of Trustee&rsquo;s Sale against your property will be in it, with its recording date, which is "
        "the fact the whole timeline hangs from. If you are not certain what stage you are at, that "
        "index will tell you in an afternoon, for nothing.</p>"
        "<p>Worth saying plainly: selling is one option among several and frequently not the best one. "
        "A reinstatement, a modification, a repayment plan or a short sale with the lender may leave "
        "you better off, and a HUD-approved housing counsellor will work through all of them with you "
        "at no cost and with no stake in which you choose. We have a stake. Weigh what we say "
        "accordingly, and go and get the free advice first.</p>"
        "<p>If selling does turn out to be right, Fresno at least keeps the mechanics cheap. Transfer "
        "tax is a flat $1.10 per $1,000 with no city tax stacked on top, so there is no boundary line "
        "in this county that quietly costs you more than the next street over.</p>"),
  faq=[("How much time do I have?",
        "<p>It depends entirely on what has been recorded and when. The statutory periods run from the "
        "recording of the Notice of Default, so that document&rsquo;s date is the one that matters. Look "
        "it up on the county index, or ask a housing counsellor to, and do that before making any "
        "decision based on what a letter claims.</p>"),
       ("Do you charge anything for this?",
        "<p>No, for this or for anything else. We are not foreclosure consultants, we do not take fees "
        "to help with a default, and we buy only as a principal for our own account. California "
        "regulates foreclosure consultants and equity purchasers closely under Civil Code sections "
        "1695 and 2945, and the short version is that anybody asking for money up front to stop a "
        "foreclosure deserves a very hard look.</p>"),
       ("Is selling better for my credit than foreclosure?",
        "<p>Often, but that is a question for a HUD-approved housing counsellor or an attorney rather "
        "than for the person who would like to buy your house. We are not going to advise you about "
        "your credit in order to get a contract signed.</p>")]),

("fresno-county", "sell-rental-property"): dict(
  h1="Selling a tenant-occupied rental in Fresno.",
  title="Sell a Rental Property With Tenants in Fresno County | HARDT",
  desc="Registered or not, inspected or not, mid-lease or month-to-month. We buy Fresno rentals occupied, tenancy intact, with no eviction first.",
  lede="Most buyers want it empty. Emptying it is the slowest and least kind part of the whole process.",
  intro=("<p>The standard advice to a Fresno landlord who wants out is to get the property vacant "
         "first, then repair it, then list it. That is months of work, real money, and it usually means "
         "moving somebody who has done nothing wrong.</p>"
         "<p>We buy occupied. The tenancy transfers with the property and in most cases the tenant "
         "simply stays, which is faster for you and considerably better for them. Mid-lease, "
         "month-to-month, Section 8, behind on rent, or a tenancy the last owner never documented "
         "properly: none of it disqualifies the property.</p>"),
  ans=("A Fresno rental can be sold with tenants in place and no eviction. The city requires rental property to be registered and requires a local contact with authority to act for the owner, which is what catches out-of-state heirs and absentee landlords."),
  facts=("killers", "recorder", "stock"),
  narr_h="The register, and who it catches out",
  narr=("<p>The part of a Fresno rental sale that surprises owners is not the tenant. It is the "
        "register. Rental property inside the city is meant to be on it, and the obligation sits with "
        "the owner rather than waiting on a notice from the city. Registration itself is free, so there "
        "is no good reason to be off it, and a property that stays unresponsive is added as "
        "noncompliant with fines attached.</p>"
        "<p>The requirement that catches people hardest is the local contact. The city wants somebody "
        "local, with full authority to act for the owner, who can be personally served with notices. An "
        "owner who moved away years ago, or an heir administering an estate from another state, often "
        "has no such person and does not find that out until something needs serving. If you have "
        "inherited a Fresno rental and are reading this from out of state, that is worth checking this "
        "week rather than at closing.</p>"
        "<p>None of it stops a sale to us. We take the property as it stands, register status included, "
        "and deal with the compliance ourselves afterwards.</p>"),
  faq=[("Do I have to evict before selling to you?",
        "<p>No, and we would rather you did not. We buy with the tenancy in place and the lease "
        "transfers with the property. In most cases nothing about the tenant&rsquo;s situation changes at "
        "all, which is rather the point.</p>"),
       ("My tenant is behind on rent. Does that change your number?",
        "<p>It is a factor, honestly, though a far smaller one than people expect, and it certainly "
        "does not stop us. What we will not do is ask you to resolve it first. Arrears are a normal "
        "part of what we take on.</p>"),
       ("The property is not registered with the city. Is that a dealbreaker?",
        "<p>No. It is worth knowing about, because it may carry fines, but it is not a reason we walk "
        "away and not something you need to fix before talking to us. Tell us where it stands and we "
        "will price it accordingly rather than find out late.</p>")]),
}

> **Default Meta spec for beginner-level clients.** Phase 5, first move: copy this file into the project folder as `meta-ad-spec.md` and swap in the client's values (client prefix `<CL>`, `{{COMPANY}}`, month and year in names, UTM campaign value, daily budget, hooks and AD numbers, pixel).

# Opt-In Funnel Meta Ad Spec (v1: beginner-level clients)

**Scope:** new, low-budget opt-in call funnel clients: $50/day, one broad ad set, 3 ads, one shared copy set. Clients with real spend or proven winners need a different spec (more ad sets, CBO). Do not stretch this one.

## 1. Campaign
- Name `Opt-In Call Funnel_Funding_Leads_<Mon><YYYY>`, no client prefix. The ad set and ads keep the client prefix `<CL>_Funding_AS1_...`. Objective Leads. Special ad category Financial products and services, United States. Auction. ABO (campaign budget OFF, A/B test off). Attribution 7-day click, 1-day view (Meta adds a 1-day engagement window by default, leave it).
- Never click Meta's "Apply now" budget-sharing suggestion.

## 2. Ad set (one, broad)
- Name `<CL>_Funding_AS1_Broad_US`. Website, Maximize number of leads, the client's own pixel only. Daily budget typed on the ad set. Start now, no end date.
- United States, 18 to 65 (Meta locks the range for this category), all genders, Advantage+ audience off, no detailed targeting, no lookalikes, no exclusions. Bid Highest volume, no cap.
- Placements, manual, Facebook and Instagram only: Facebook Feed, Facebook profile feed, Instagram feed, Instagram profile feed, Instagram Stories, Facebook Stories, Instagram Reels, Facebook Reels, Facebook in-stream reels, Ads on Facebook Reels. Off: Marketplace, right column, Explore, Business Explore, Threads, search, marketing messages, Audience Network, Messenger.
- This 10-placement set is a test. The safer set is 6, without profile feeds and in-stream. CUT RULE at the 72h read (needs 15 opt-ins): cut any profile feed or in-stream placement that spent money with zero qualified Leads or has a cost per qualified Lead above 2x Facebook Feed. If it spent under $10, leave it one more cycle.

## 3. Ads
- Names `<CL>_Funding_AS1_AD#_<Hook>`, with the Media Library AD number. The name is `utm_content`, so never rename after launch. CTA Learn More. Website URL is the lander only. Advantage+ creative enhancements all off.
- URL parameters box (not the URL field): `utm_source=facebook&utm_medium=cpc&utm_campaign=<cl>_funding_<mon><yyyy>&utm_content={{ad.name}}&utm_term={{placement}}`
- The client's creatives live in the Business Media Library. Download them, name each file `<Hook> - <original name>.mp4` from what the video says, and keep the AD number.

## 4. How many ads at a given budget
- At $50/day launch 3 ads. At $100/day, 5 ads. At $150/day, 7 ads. Each ad needs about $50 of spend by 72 hours for an early read, and Meta puts 60 to 80 percent of spend on 1 or 2 ads anyway.
- One ad per distinct hook. Held ads go in as NEW ads on day 4 or 5 after the 72h read, never by editing a live ad.
- Do not launch a duplicated hook with a second script until the first has a read.

## 5. Optimization event
- Optimizing on the qualified Lead event at about 1 event a day cannot exit learning (about 50 events a week per ad set).
- Choose before Publish: keep `Lead` on the qualified page (what the page templates do), or fire `Lead` on the step-1 contact submit and keep the qualified event as a custom conversion (`QualifiedLead`). The second needs a page edit.

## 6. Shared copy set (one set for every ad)
5 primary texts and 5 headlines, loaded identically on EVERY ad, never per-ad sets. Results read by VIDEO, not by text.

If `local/funding-copy-proven.md` exists, paste its "Meta ad copy" section here. Otherwise write one text and one headline for each angle:

1. What lenders see before an application
2. Cost of applying at random
3. Wrong-fit financing
4. The full underwriting picture
5. Funding built around the purpose of the money

Rules:
- Each line true to every video in the campaign. No line contradicts or over-promises against any one video.
- Primary text: first 125 characters strong, about 600 max. Headline: under 40 characters, makes sense on its own (Meta mixes headlines and texts).
- No price, fee, dollar amounts, timeframes, guarantees, approval promises, results, testimonials, credit score numbers or rates unless the client confirmed them in writing.
- Special ad category: nothing may assert or imply the viewer's financial condition. Question hooks like "Getting denied?" are the usual rejection risk.
- No emojis, no ALL CAPS, no em dashes.
- Every text ends sending people to the application on the next page. Never a booking or DM call to action.

## 7. Creative checks (you decide, Claude reports)
Transcribe every creative (Whisper) and list any dollar amount, timeframe, rate claim, credit-score line, viewer-attribute line or booking call to action. The client may accept the risk; record that. If Meta rejects, first suspects: dollar amounts, 0%, "you've got good credit". Trim fixes: dollar amount to "significant capital", delete the timeframe, delete the rate, blur any balance graphic. An end card only fixes on-screen text, never the voiceover.

## 8. Pre-publish audit (all yes)
1. Landing pages live, `qa_gates.py pages` exit 0.
2. Workflow published and a TEST lead creates 1 contact, the right tag and 1 opportunity (`qa_gates.py leads` exit 0).
3. The client's own pixel at ad set level and nowhere else.
4. Exactly the intended ads in the tree, held ads deleted.
5. UTM string in the URL parameters box of every ad.
6. Enhancements off.
7. Review and Publish screen shows 1 campaign, 1 ad set, N ads, no errors.
8. 72-hour review time is on the calendar.

## 9. Lander theme from the client's VSL
Sample the first slide of the client's VSL (Vimeo oEmbed thumbnail, `https://vimeo.com/api/oembed.json?url=<vimeo url with hash>`) and use its colors on ALL pages of the funnel, not a template palette. Do this at intake when the VSL exists, so the pages and the ads match from the start.

## 10. Lander layout
The `/apply` hero reads: eyebrow, H1, lead line, VSL, form, trust row. Mobile: video directly above the form. Desktop (960px and up): VSL left, form right. `assets/apply.html` already does this. Unlisted Vimeo videos need the `?h=<hash>` parameter from the embed code. Saving in the GHL page builder does not publish an already-published page, click the page Publish too.

## 11. Kill and scale rules ($50/day)
**Nothing counts until 72 hours AND at least 15 opt-ins.** First 72 hours: no changes except a broken link, a rejected ad or a pixel not firing. Never edit a live ad.

| Metric | Scale | Hold | Cut or fix |
|---|---|---|---|
| Cost per opt-in | $30 or under | $31 to $40 | Above $40 for 3 days |
| Cost per qualified Lead | $60 or under | $61 to $90 | Above $90 for 3 days |
| Qualified rate | 50% or more | 35 to 49% | Below 35% for 3 days: messaging problem, not budget |
| Link CTR | 2% or more | 1.5 to 1.99% | Below 1.5%: hook problem |
| 3-second view rate per video | 30% or more | 20 to 29% | Below 20% after 5,000 impressions: turn off that video only |
| Frequency | under 1.5 | 1.5 to 2.4 | 2.5: add new creatives as new ads, never a cut trigger |
| Setter speed to first call | 5 min or less for 90% | median 6 to 15 min | median over 15 min: fix staffing |
| Setter contact rate | 60% or more | 40 to 59% | Below 40%: fix process and number reputation |

**To raise budget:** +20% every 3 days, only after a full 3 days with no edits and with cost per opt-in at $30 or under and the setter meeting speed and contact rates. Past the first booked calls, also require cost per booked call of $150 or under (5 or more booked, 7-day window), and never raise while close rate is under 10% on 10 or more shown calls.

**Order of fixes:** the worst step after the click first (show rate, setter speed, close rate). Ads last. Turn off a single failing video before touching the ad set.

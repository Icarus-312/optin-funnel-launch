# Funding copy template (structure)

One row per copy token in `assets/*.html`. Use it to write the 3 pages for a business funding client.

**Which source to use**
1. If `local/funding-copy-proven.md` exists, take its lines and fill its blanks.
2. If not, write each token from the structure below, using only the client's confirmed claims.

## Rules

- A blank in `[BRACKETS]` is filled only from a claim the client confirmed in writing. No confirmation means delete the line or use the no-claim version. Never carry an amount, rate or timeframe over from another client.
- The question count in any line must match the live survey.
- Service model (done-with-you or done-for-you) matches on the ads, lander and confirmation pages.
- Every promise (call time, missed-call text, same-day specialist) needs a named owner. No owner means cut it.
- No em dashes. No income claims. No invented testimonials.

## Lander (`apply.html`)

| Token | What it does | Structure |
|---|---|---|
| `EYEBROW` | Names the audience | "For [AUDIENCE]" |
| `H1_HTML` | The one promise | "[Outcome] for [audience], even if [common obstacle]". No-claim version: "Get A Clear [Offer] For Your Business". Wrap one key phrase in `<span class="accent">` |
| `HERO_SUB` | Need plus next step | Name the need, 2 or 3 things they want to avoid, then "Answer [N] quick questions" |
| `CTA` / `PAGE_TITLE` | Button and tab title | "See What I Qualify For" / "See What You Qualify For" |
| `WAIT_TEXT` | Spinner | "Analyzing your profile..." |
| `TRUST_1-3` | Strip under the hero | Three short facts: process, service model, one confirmed term |
| `CONTACT_TRUST_1-3` | Under the submit button | Cost of the call, privacy, one confirmed reassurance |
| `WHY_H2` / `WHY_BODY` | Why applying alone fails | Headline contrasts their way with yours. Body: what goes wrong, what you do instead, in 3 to 5 sentences |
| `STEP1-3_T` / `STEP1-3_B` | How it works | Review, plan, execute. Title of 2 to 4 words, one sentence each |
| `PATHS_H2` / `PATH_A_T` / `PATH_A_1-5` / `PATH_B_1-5` | Two paths | A is doing it alone, B is the client's way. Five short parallel lines each |
| `VSL_DEPTH_BODY` | Second video intro | One sentence: who is on camera and the 2 or 3 things covered. Must match the video |
| `RISK_H2` / `RISK_BODY` | Remove risk | What the call costs, what they keep if they say no |
| `FAQ_HTML` | 5 or 6 questions | What the call is, cost, credit impact, timeline, funding types, rate terms. Only answer what is confirmed |
| `FINAL_H2` / `FINAL_BODY` | Last push | Restate the contrast, then the same next step as the hero |
| `DISCLAIMER` | Footer | Use the one in `funding.md` |

## Qualified page (`apply-qualified.html`)

| Token | What it does | Structure |
|---|---|---|
| `SETTER` / `CALLER_ID` | Who calls, from where | Real name and number |
| `CALL_OUTCOME` | Finishes "Pick up and we'll ..." | The one thing the call delivers |
| `CALL_STEP_2` / `CALL_STEP_3` | Call agenda | What gets reviewed, then what happens if it is a fit |
| `READY_3` | Third thing to have ready | One question or fact to bring |
| `FAQ_FREE` | Is the call free | Direct yes or no, confirmed |
| `FAQ_MISSED` | Missed call | Only promise a text if someone owns it |
| `TRUSTLINE` | Line above footer | 2 or 3 confirmed reassurances |

## Unqualified page (`apply-unqualified.html`)

| Token | What it does | Structure |
|---|---|---|
| `UNQUALIFIED_NEXT` | One honest next step | What to improve before coming back. No pitch |

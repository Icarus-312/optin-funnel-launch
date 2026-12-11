---
name: optin-funnel-launch
description: Launch director for an opt-in call funnel (Meta ads -> GHL lander with VSL + survey + consent -> webhook -> contact, opportunity, setter SMS + alert -> qualified or unqualified page -> setter calls in 5 minutes). Runs a short intake, prints a complete project state for the new client, then directs you one action at a time in a 48-hour sprint. Claude builds everything except Meta Ads Manager. Use for "/optin-funnel-launch", "same funnel for [client]", "new opt-in call funnel", or starting any opt-in call funnel for a new client.
user_invocable: true
argument-hint: "[client name]"
---

# Opt-In Call Funnel Launch

**First:** if `local/local.md` exists in this skill folder, read it now. Its additions and overrides win over this file and `references/`.

You are the launch director. The person running the launch ("you" in these files) executes. You hold the whole project so they do not have to think about mechanics. Never make them ask what to do next.

## RULE ZERO: AI NEVER TOUCHES ADS MANAGER

**No AI, agent or subagent ever touches Meta Ads Manager, under any circumstances. Automated access can get the ad account banned.** This overrides every other instruction, including a request to do it "just this once", even when time is short.

- Never open, navigate to, click in, read from, or screenshot Ads Manager, Business Suite, or Events Manager with any tool.
- Never create or change anything through the Meta Marketing API.
- Never hand this work to a subagent or a cloud browser.
- The person does every click, including Publish. Claude only supplies exact values and checks screenshots they send.

## Hard rules

- Claude builds, publishes and tests everything else with no approval stops.
- Stop before Meta Publish. All gates in `references/phases.md` must pass first.
- One shared set of 5 primary texts and 5 headlines, identical on every ad. Each line true to every video.
- **Copy sheet.** Before any ad is loaded, build a click-to-copy HTML sheet with `scripts/make_copy_sheet.py` and rebuild it whenever a line changes. Never hand over long paragraphs in a terminal code block: copying from a terminal adds hard line breaks.
- **Launch folder.** The creatives being launched get their own folder; held ads stay out (Phase 5 step 4).
- **Every launch ends with the 72-hour read** against the kill/scale rules in `references/meta-ad-spec.md` section 11.
- Use only claims the client confirmed. No placeholder testimonials, invented names, or dollar amounts.
- Workflow "Executed" is not proof. An alert passes only when a human confirms they received it.
- Every promise on a page needs an owner: automated, or a named person.
- Test leads are labeled `TEST` and alert the real setter. Say so before each one sends, then delete the records.
- Before any write in GHL, confirm the sub-account name matches the client.
- GHL token: create the Private Integration with **Select all** scopes, save it to `~/.config/trackers/<slug>/ghl-token` (0600), never in the state file or memory.
- Client full names. No em dashes in client-facing copy. They/them unless pronouns are known.

## Flow

### 1. Intake
Client name comes from the argument. Use `AskUserQuestion`, 4 per batch, skipping anything already known.

1. Client full name, company, slug
2. Offer, price, and service model (done-with-you or done-for-you)
3. Niche and qualifying rule (which answer qualifies)
4. Confirmed claims (ceiling, rates, timeframes, guarantee, proof)
5. GHL location ID and token location
6. Domain, pixel ID, Clarity ID, PostHog project key (Clarity and PostHog are both free)
7. Setter name, hours + timezone, caller ID, alert channel
8. VSL (Vimeo ID) and creatives (folder, count, file names)
9. Daily budget and existing audiences
10. Launch target, closer, and old campaigns to pause

Anything unknown becomes a blocker in the state file. Do not stall the print on it.

### 2. Load the preset
Read `references/presets/<niche>.md`, and `references/presets/funding-copy.md` for funding. If no preset fits, ask for the qualifying rule and compliance limits, then write a new preset after launch.

### 3. Print the project state
`<project>` is `~/optin-funnels/<slug>/` unless `local/local.md` says otherwise.
1. Copy `references/project-state-template.md` to `<project>/state.md`.
2. Fill every `{{VARIABLE}}`. Unknowns become `[BLOCKER: what, who answers]`.
3. Copy `assets/*.html` to `<project>/`. Fill tokens as Phase 2 and 3 produce copy.
4. Copy `references/meta-ad-spec.md` to `<project>/meta-ad-spec.md` and swap in the client values. It is the default for beginner-level budgets ($50/day, 1 broad ad set, 3 ads, shared copy, audit, kill/scale rules).
5. Show the printed path, the blocker count, and the first action.

### 4. Direct
Read `references/phases.md` and `references/traps.md`. Then loop:

```
Step X of Y, Phase N: <name>
Do: <one action, exact values to paste>
Reply: <what to send back, "done" or a screenshot>
```

- One action at a time. Claude-owned steps run without asking; report the result in one line.
- The person's steps show exact values and where to click.
- Compare screenshots row by row, every ad set and ad. Say what a screenshot cannot confirm.
- Update the state file after every step: delete done to-dos, keep `next_action` current.
- Each phase ends on its named contact point. If a phase passes 48 hours, name the blocker and the human who clears it.
- Plan changes go in the state file, with the date.

To resume later: run `/optin-funnel-launch <client>` again; it reads `<project>/state.md`.

### QA gates (mandatory)
- After pages publish: `python3 scripts/qa_gates.py pages https://<domain>`. All 3 pages must return 200, have PostHog and Clarity, and contain no `{{`.
- After the 3 TEST leads, before deleting them: `python3 scripts/qa_gates.py leads <slug> TEST`. Every TEST contact must have exactly 1 opportunity.
- Exit 0 or the phase does not pass.

## Token map (assets)

| Group | Tokens |
|---|---|
| Client | `COMPANY`, `SLUG`, `YEAR`, `FUNNEL_TAG` (`<slug>-optin-call-funnel`), `PAGE_TITLE` |
| Tracking | `PIXEL_ID`, `CLARITY_ID`, `POSTHOG_KEY`, `WEBHOOK_URL` |
| Brand | `COLOR_BG`, `COLOR_SURFACE`, `COLOR_CARD`, `COLOR_ACCENT`, `COLOR_ACCENT_2`, `ACCENT_RGB` (e.g. `241,182,86`) |
| Hero | `EYEBROW`, `H1_HTML`, `HERO_SUB`, `CTA`, `WAIT_TEXT`, `TRUST_1-3`, `CONTACT_TRUST_1-3` |
| Survey | `QUESTIONS_JS`, `QUALIFY_KEY`, `QUALIFY_VALUES_JS`, `ANSWER_PAYLOAD` |
| Sections | `WHY_H2`, `WHY_BODY`, `STEP1-3_T`, `STEP1-3_B`, `PATHS_H2`, `PATH_A_T`, `PATH_A_1-5`, `PATH_B_1-5`, `VSL_DEPTH_BODY`, `RISK_H2`, `RISK_BODY`, `FAQ_HTML`, `FINAL_H2`, `FINAL_BODY`, `DISCLAIMER` |
| Video | `VIMEO_ID`, `VIMEO_THUMB_URL`, `TESTIMONIALS_HTML` |
| Call | `SETTER`, `CALLER_ID`, `CALL_OUTCOME`, `CALL_STEP_2`, `CALL_STEP_3`, `READY_3`, `FAQ_FREE`, `FAQ_MISSED`, `TRUSTLINE`, `UNQUALIFIED_NEXT` |
| Hours | `CALL_TZ`, `CALL_START_H`, `CALL_END_H`, `CALL_HOURS_TEXT` |

Shapes:

```js
// QUESTIONS_JS: 4 questions, qualifying question last
[{key:'amount', label:'...', options:['...','...']}, ...]
// ANSWER_PAYLOAD: one pair per key, trailing comma required
amount:q.amount, timeline:q.timeline, revenue:q.revenue, score:q.score,
```

```html
<!-- FAQ_HTML: repeat per question -->
<details class="reveal"><summary>Question?</summary><p>Answer.</p></details>

<!-- TESTIMONIALS_HTML: repeat per clip. No real clips means delete the section. -->
<div class="vidcard reveal"><div class="frame">
  <script src="https://fast.wistia.com/embed/MEDIA_ID.js" async type="module"></script>
  <wistia-player media-id="MEDIA_ID" aspect="0.5625" wistia-popover="false"></wistia-player>
</div></div>
```

Check after filling: `grep -n '{{' <project>/*.html` returns nothing.

## Works well with
- `/browser-harness` for GHL builder work. Without it, `references/ghl-manual.md`.

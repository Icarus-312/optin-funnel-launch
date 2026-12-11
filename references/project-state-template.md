---
type: project
status: active
priority: 1
category: {{CATEGORY}}
last_updated: {{TODAY}}
next_action: "{{FIRST_ACTION}}"
goal: "Launch {{CLIENT_FULL_NAME}}'s opt-in call funnel in 48 hours: Meta ads to {{DOMAIN}}/apply, setter calls in 5 minutes."
---

## Resume Here

**Where we stopped ({{TODAY}}):** Project state printed. Phase 1 of 6.
**Next physical action:** {{FIRST_ACTION}}
**How to resume:** Fire `/optin-funnel-launch {{CLIENT_FULL_NAME}}`. The director reads this file, `phases.md`, and `traps.md`, then gives one action at a time.
**RULE ZERO:** No AI ever touches Meta Ads Manager, under any circumstances. It risks an ad account ban. You do every click, including Publish.
**Gotchas:** `~/.claude/skills/optin-funnel-launch/references/traps.md`.

---

## Blockers

{{BLOCKER_LIST}}

---

## Human To-Do (Order of Operations)

**Active**
- [ ] {{FIRST_ACTION}}

**Phase gates (delete when passed)**
- [ ] Phase 1: {{CLIENT_FULL_NAME}} confirms claims and qualifying rule
- [ ] Phase 2: Copy written, every claim confirmed
- [ ] Phase 3: Pages live, phone test passes
- [ ] Phase 4: Setter confirms all 3 test alerts
- [ ] Phase 5: Row-by-row Meta check passes, one campaign listed
- [ ] Phase 6: You click Publish, first real lead called
- [ ] Phase 5 step 7-8: 72h review on the calendar, kill/scale rules written below
- [ ] Phase 7: 72h read done (due: [BLOCKER: launch time not known yet]), each Meta change applied one at a time

---

## The Funnel

1. Meta ad -> `{{DOMAIN}}/apply`: VSL + 4-question survey + contact + consent.
2. Page POSTs to GHL webhook -> contact -> tag -> Slack `{{SLACK_CHANNEL}}` + SMS to {{SETTER}} -> opportunity in the sales pipeline, stage `New Lead` (last, so it cannot block the alert).
3. Qualified: `/apply-qualified?via=survey`, fires `Lead`. Unqualified: `/apply-unqualified`, PageView only.
4. {{SETTER}} calls within 5 minutes during {{CALL_HOURS_TEXT}}, books {{CLOSER}}.

## Client Facts

| Item | Value |
|---|---|
| Client | {{CLIENT_FULL_NAME}}, {{COMPANY}} |
| Offer + price | {{OFFER}}, {{PRICE}} |
| Service model | {{SERVICE_MODEL}} |
| Niche preset | {{NICHE}} |
| Qualifying rule | {{QUALIFY_RULE}} |
| Setter + hours | {{SETTER}}, {{CALL_HOURS_TEXT}} |
| Caller ID | {{CALLER_ID}} |
| Closer | {{CLOSER}} |
| Budget | {{DAILY_BUDGET}} |
| Launch target | {{LAUNCH_TARGET}} |

## Claims Ledger

| Claim | Client confirmed | Ad | Lander | Confirmation |
|---|---|---|---|---|
{{CLAIMS_ROWS}}

## Promise Ledger

| Promise | Page | Owner | Automated or manual |
|---|---|---|---|
| Call in 5 minutes | qualified | {{SETTER}} | manual |
| After-hours callback | qualified | {{SETTER}} | manual |
| Text after a missed call | qualified FAQ | {{SETTER}} | decide in Phase 4 |
| Pre-call emails | qualified | Claude | build in Phase 4 |

## Build Details

| Item | Value |
|---|---|
| Local pages | `<project>/` |
| GHL location | `{{GHL_LOCATION}}` |
| GHL creds | `~/.config/trackers/{{SLUG}}/{ghl-token,ghl-location}` |
| Funnel ID | {{GHL_FUNNEL_ID}} |
| Page-builder IDs | {{GHL_PAGE_IDS}} |
| Workflow ID | {{GHL_WORKFLOW_ID}} |
| Webhook | {{WEBHOOK_URL}} |
| Pixel | `{{PIXEL_ID}}` |
| Clarity | `{{CLARITY_ID}}` |
| PostHog tag | `{{FUNNEL_TAG}}` (key `{{POSTHOG_KEY}}`) |
| VSL | Vimeo `{{VIMEO_ID}}` |
| Creatives | {{CREATIVES_LINK}} |
| Chrome profile | {{CHROME_PROFILE}} |
| Client Slack | {{CLIENT_SLACK}} |

## Meta Spec

Default: `<project>/meta-ad-spec.md` (copied from the skill's `references/meta-ad-spec.md`, beginner-level clients, v1). Kill/scale rules are section 11. Paste the client's final values (campaign name, ad set, ad names, copy set, UTMs) here.

## Change Log

- {{TODAY}}: Project state printed from `/optin-funnel-launch`.

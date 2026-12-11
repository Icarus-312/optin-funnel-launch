# Phases (48-hour sprint)

Each step is tagged **Claude** or **You** (the person running the launch). A phase is done only when its contact point happens.

`<project>` is the client's folder, `~/optin-funnels/<slug>/` by default.

## Phase 1: Intake and claims (hours 0-4)
1. **Claude:** Run intake, print the state file, copy the assets.
2. **Claude:** Read what exists for offer facts: call notes, client chat, current funnel.
3. **Claude:** Draft the claims list: ceiling, rates, timeframes, service model, proof, guarantee, qualifying rule, routing of "Not sure" answers, price on page or not.
4. **You:** Send the claims list to the client. Claude drafts the message.
5. **Claude:** Record each answer as confirmed or cut.

**Contact point:** client confirms the claims and the qualifying rule.

## Phase 2: Copy (hours 4-10)
1. **Claude:** Write the lander copy from `references/presets/funding-copy.md` (use `local/funding-copy-proven.md` lines if that file exists), with confirmed claims only. Section order: eyebrow + H1 + sub, video and quiz in hero, trust row, why, 3 steps, two paths, second video, risk reversal, FAQ, final CTA. Another niche uses the same token structure.
2. **Claude:** Write the confirmation page copy: qualified and unqualified.
3. **Claude:** Check every line against the confirmed claims. Conflicts go to you, one at a time.
4. **Claude:** Fill the copy tokens.

**Contact point:** every line traces to a confirmed claim and you have approved the copy.

## Phase 3: Pages on GHL (hours 10-20)
1. **You:** Create the funnel in GHL with steps `/apply`, `/apply-qualified`, `/apply-unqualified`. Each page holds one Custom Code block. Claude can do this if browser-harness reaches the account.
1b. **Claude:** Get a Private Integration Token. Settings > Private Integrations > Create new integration, name `Claude Opt-In Funnel`, Scopes tab > **Select all**, Create, then Confirm the Security Risk dialog. The token shows once. Save it (mode 0600) to `~/.config/trackers/<slug>/ghl-token` and the location ID to `ghl-location`, never print it, never put it in the state file. Verify with `GET /locations/<id>` (200, name matches the client). Also run `GET /opportunities/pipelines`: the sales pipeline's FIRST stage must be `New Lead` (add it in the UI if missing).
2. **Claude:** Create the workflow trigger first, so `WEBHOOK_URL` exists (Phase 4 step 1).
3. **Claude:** Fill the remaining tokens, confirm `grep -n '{{' <project>/*.html` is empty.
4. **Claude:** Publish each page. With browser-harness: click block, Open Code Editor, `iframe_target("page-builder.leadconnectorhq")`, `.CodeMirror.CodeMirror.setValue`, read back, Save, Publish. Without it, walk through `references/ghl-manual.md`.
5. **Claude:** Verify by live fetch, and at 375 px if Playwright is available: title, H1, no overflow, nothing under 16px. Every page needs both PostHog and Clarity. Dropoff numbers need `contact_submitted` and `score_answered` events plus a GHL tag report.
5b. **Claude:** `python3 scripts/qa_gates.py pages https://<domain>` must exit 0.
6. **You:** Phone test on iPhone: Safari plus Facebook and Instagram in-app browsers, tap for sound.

**Contact point:** pages are live and your phone test passes.

## Phase 4: Automation (hours 10-28)
Without browser-harness, Claude walks you through `references/ghl-manual.md` for the workflow.

1. **Claude:** Build workflow `<Client> Call Funnel Opt-ins`: Inbound Webhook -> Create Contact -> Create Opportunity -> SMS to setter -> Slack or email alert -> If/Else on `qualified` -> tags `<slug>-optin-qualified` or `<slug>-optin-unqualified`. Create Opportunity is NOT optional: a funnel with a contact and no opportunity is not done.
1b. **Claude:** Create Opportunity settings: pipeline = the client's sales pipeline (`GET /opportunities/pipelines`, never guess), stage = FIRST stage `New Lead`. Use the action named `Create opportunity`, NOT `Create/update opportunity` (deprecated). The Pipeline dropdown defaults to the first pipeline alphabetically, so always pick it explicitly. Keep duplicate opportunities disabled. Place it as the LAST action of the branch every lead passes through first, AFTER the alerts, so a failed opportunity can never block the alert. Read the action back after saving.
2. **Claude:** Create custom fields for each answer, the 5 UTMs, and consent + timestamp. Map them.
3. **Claude:** The alert starts with `alertLabel`: `🔥 QUALIFIED` or `Not qualified`.
4. **Claude:** Build the qualified pre-call sequence. Unqualified leads must not get it. Add consent-gated client messages only.
5. **Claude:** Tell you the test leads are about to alert the setter, then run 3 leads through the real page: `TEST Q1`, `TEST DQ`, `TEST NS` (not sure).
6. **Claude:** Check each contact: fields, UTMs, consent timestamp, tags, sequence, and exactly ONE opportunity in the right pipeline at stage `New Lead`. Run `python3 scripts/qa_gates.py leads <slug> TEST` (must exit 0).
7. **You:** With Events Manager Test Events open, confirm `Lead` fires on the qualified test and not on the disqualified one.
8. **You:** Get the setter receipt: all 3 alerts within 1 minute, real values, fire emoji on qualified only.
9. **Claude:** Test that unchecked consent blocks the submit. Check real inbox delivery.
10. **Claude:** Delete test contacts and opportunities. Confirm with a re-fetch.

**Contact point:** setter confirms real receipt of all 3 alerts.

## Phase 5: Meta build (hours 20-40)

**RULE ZERO: no AI touches Ads Manager, ever. It risks an ad account ban. You do every click in Meta. Claude works only from values it supplies and screenshots you send.**

Start from `<project>/meta-ad-spec.md` (copied from `references/meta-ad-spec.md`). Bigger-budget clients need a different spec, not edits to this one.

1. **Claude:** Fill the spec with this client's values and the shared copy set (spec section 6): ONE set of 5 primary texts and 5 headlines for every ad.
2. **Claude:** Compare the spec against the state file and live pages. Flag conflicts first.
3. **You: FIRST ACTION inside Ads Manager, before any campaign is created: apply a `Funnel View` column preset.** Columns, Customize columns, add these 28 in this order, then arrow next to Save, Save as new preset, name it `Funnel View`. Check: "28 columns selected". Pick the preset on every campaign and ad set. Gate: Claude does not give the campaign-level step until you send a screenshot showing it.
   1 Ad set (pinned) | 2 Delivery | 3 Amount spent | 4 Results | 5 Cost per result | 6 Result rate | 7 CPM | 8 CTR (link click-through rate) | 9 Link clicks | 10 CPC (cost per link click) | 11 CPC (all) | 12 3-second video plays rate per impressions | 13 3-second video plays | 14 Reach | 15 Impressions | 16 Frequency | 17 Video average play time | 18 Budget | 19 Schedule | 20 Ends | 21 Attribution setting | 22 Actions | 23 Bid strategy | 24 Last significant edit | 25 Quality ranking | 26 Engagement rate ranking | 27 Conversion rate ranking | 28 Ad set name
4. **Claude, BEFORE the ad level: build the launch folder.** Create `<project>/launch/VERTICAL/` and `launch/SQUARE/` and COPY in only the files of the ads in the launch set (`cp -n`, check each copy with `cmp`). Held ads never go in. If the set changes, add new files, move dropped ones to `<project>/not-launching/`, and re-list. You upload only from `launch/`.
   **Then build the copy sheet.** Never paste copy from a terminal code block (it adds hard line breaks). Show you the final 5 headlines and 5 texts first, then run
   `python3 scripts/make_copy_sheet.py <copy.json> --out <project>/copy-sheet.html --extra "Call to action (pick from the dropdown)=Learn More" --extra "Website URL=<ad URL>" --extra "Display link=<domain>" --extra "URL parameters=<UTM string>"`
   and open it in your browser. `<copy.json>` is `{"texts":[{"label":"...","value":"..."}],"heads":[...]}`. Rebuild whenever a line changes.
   **You:** Build in Ads Manager, one check at a time. At the ad level, load all 5 primary texts and all 5 headlines on every ad (Add another text option). Claude checks each against the spec in your screenshot, including stray leading spaces.
5. **You:** Screenshots for each level. Claude compares row by row, all ad sets and ads.
6. **You:** Save, then open Review and Publish without clicking Publish. It must list only the new campaign, with the expected ad set and ad counts, and no errors.
7. **You:** Put a 72-hour review on your calendar (planned launch time + 72h).
8. **Claude:** Write the review time and the kill/scale rules (spec section 11) into the state file.

**Contact point:** row-by-row check passes and exactly one campaign is listed.

## Phase 6: Launch (hours 40-48)
Gate. All must be true before you click Publish:
- [ ] All 3 test paths passed and test records are deleted
- [ ] Setter confirmed the alert and the caller ID
- [ ] Clarity and PostHog are live on all 3 pages (`qa_gates.py pages` exit 0, run after the last page edit)
- [ ] Privacy and Terms resolve to real pages, or you accepted the risk
- [ ] Lead coverage is confirmed for the start time
- [ ] Every page promise has an owner
- [ ] Old drafts are discarded
- [ ] 72-hour review is on the calendar

Then:
1. **You:** Click Publish. Watch processing.
2. **You:** During processing, run one test opt-in and confirm `Lead` in Test Events. Claude deletes the record.
3. **You:** Pause old campaigns at launch.
4. **You:** After processing, build per-creative exclusion audiences if the client wants them. Videos only appear in the picker once the live ads upload them. The campaign flips to draft, which is normal. Publish again.
5. **Claude:** Check the first real lead end to end.
6. **Claude:** Record the launch time in the state file and the 72-hour due time with its time zone.

**Contact point:** first real lead is called by the setter.

## Phase 7: 72-hour read
1. **You:** In Ads Manager with the `Funnel View` preset, set the date range to since launch and screenshot campaign, ad set and ad levels.
2. **Claude:** Pull qualified leads, opportunities and booked calls from GHL. Compare pixel results to GHL qualified (within 1). A mismatch means fix tracking before trusting any cost per lead.
3. **Claude:** Apply the rules in `meta-ad-spec.md` section 11 and give each change one at a time with exact values. You click every one.
4. **Claude:** Log every change in the state file. Each change starts a new 72-hour clock.

**Contact point:** the first keep, cut or scale decision is made and applied.

# Traps

Every item came from a real failure on a past launch. Check the gate before leaving its phase.

## 1. Copy vs page mismatch (Phases 2, 3, 5)
- Question count in ad copy must match the live survey. "Two quick questions" ran against a 4-question page.
- Service model must match everywhere. Done-for-you ad copy conflicted with done-with-you on the page and had to be changed on 6 ads.
- Placeholder testimonials shipped on a lander, with made-up amounts. No real clips means no section.
- Client answers overrule drafted copy. The person running the launch overrules all.
- **Gate:** one row per claim: ad, lander, confirmation page, client confirmation.

## 2. Unproven alerts (Phase 4)
- GHL step shows Executed and SMS shows Success. Neither proves the setter saw it.
- Slack merge tags show as raw text in the editor. Only a real post proves they resolve.
- SMS tier caps can drop texts. Check the client's cap, and have a second channel.
- **Gate:** the setter says "got it" and the alert shows real values.

## 2b. Contact with no opportunity (Phase 4)
Workflow runs, contact is tagged, alerts land, and the lead is in no pipeline, so nobody sees it on a board. Fix: Create Opportunity (Phase 4 step 1b), and the test check counts the opportunity, not only the contact.

## 3. Late-found promises (Phases 1, 2, 4)
Before Phase 3 ends, list every promise on every page with its owner:
- "Calling in 5 minutes" needs after-hours copy and a staffed setter.
- "We'll text you if you miss the call" is manual unless automated.
- "Same-day specialist" needs a closer calendar.
- Pre-call email sequence: confirm it exists.
- Consent and submit time must be stored. Create the fields in Phase 4.
- Check `/privacy-policy` and `/terms` resolve in Phase 1, not launch week.
- A "Not sure" answer that routes qualified sees "You Qualify". Decide in Phase 1.
- Client video still unfilmed at launch: the slot is an HTML comment, not a blocker.
- **Gate:** no promise without an owner.

## 4. Old drafts and bad pairs (Phase 5)
- An old draft published with a rebuild doubles spend. Review and Publish must list one campaign.
- After duplicating, each ad name and video must match its ad set. Renaming an ad does not change the video.
- Keep ad set names once leads attach. They feed `utm_term`.
- Small exclusion audiences can hurt delivery.
- Meta shows start times in the ad account time zone.
- Save was assumed, not confirmed. Click Save and see it.
- **Gate:** row-by-row comparison, every ad set and ad.

## GHL mechanics
- Check the browser profile before opening GHL. A wrong profile can redirect into a different client. Confirm the sub-account name before any write.
- GHL REST: token and location from `~/.config/trackers/<slug>/`, header `Version: 2021-07-28`, and a `User-Agent` header.
- No workflow API. Workflows are built in the UI.
- PIT scopes: click **Select all**, never hand-pick. The scope list is virtualized and a JS `.click()` on a row does not toggle it; Select all is one real click on the header checkbox. The token appears once.
- Adding the `New Lead` stage: Add stage appends at the bottom and the table shows only about 6 rows, so it can look like it vanished. Type the name once and press Tab. REST cannot add or reorder stages.
- Create Contact dedupes on phone + email. Test with unused values.
- Keep funnel-level Head and Body tracking empty. Double PageView otherwise.
- SMS body with merge tags: set it through the editor API when automating; typed lines can vanish.
- Publish screenshots can show old "Last saved" labels. Trust the live fetch. CDN cache is about 60 s.

## GHL builder over CDP (browser automation only)
- The workflow builder runs inside an iframe (`client-app-automation-workflows.leadconnectorhq.com`). Run JS against that iframe. If the same workflow is open in two tabs, pick the visible one.
- Clicks only register while the tab is foreground: bring it to front first. Save each action and the workflow after every batch of fields.
- Mapping fields: type `{{inboundWebhookRequest.<key>}}` into the editor and it becomes a chip. Never Cmd+A on the canvas (it selects nodes and opens a delete dialog).
- Clear the field search before typing the next field name, and verify rows by reading panel text.
- Deleting a workflow folder only moves its workflows out.
- The contacts list is search-indexed: a deleted contact can show for about 20 s.

## Tracking
- `Lead` fires on the qualified page only, gated on `?via=survey`, once per session. Unqualified fires PageView only.
- GHL source shows the pixel code twice: once in the Custom Code block, once as an escaped copy in hydration data. That copy does not run.
- Confirm the pixel is the client's. Its display name can mislead.
- A DNS blocker can hide Clarity on your network. Verify from a phone on cellular.
- Headless screenshots can show reveal-on-scroll content as blank.
- Block tracking during page tests that are not the 3-path test, or fake `Lead` events land on the client's pixel.
- A demo copy of a GHL page hosted elsewhere needs its own `<!doctype html>` and viewport meta tag, or it renders at desktop width on a phone.

# GHL by hand (when browser automation is not available)

Claude gives these one step at a time and checks a screenshot after each.

## Pages
1. Sites > Funnels > New funnel, name `<Client> Call Funnel`.
2. Add 3 steps with paths `apply`, `apply-qualified`, `apply-unqualified`.
3. Open a step's page. Add one full-width section, then one Custom Code element. Remove section padding.
4. Copy the file to your clipboard, so no line breaks get added:
   - Mac: `pbcopy < <project>/apply.html`
   - Windows: `Get-Content -Raw <project>\apply.html | Set-Clipboard`
   - Linux: `xclip -selection clipboard < <project>/apply.html`
5. In the element, Open Code Editor, select all, paste, Save.
6. Click the page **Save**, then **Publish**. Save alone does not update an already-published page.
7. Repeat for the other two pages.
8. Leave funnel-level Head and Body tracking empty. The pixel lives in each page.

## Workflow
Automation > Workflows > Create, from scratch. Name `<Client> Call Funnel Opt-ins`.

1. Trigger: **Inbound Webhook** (premium, charged per run). Copy the URL. Claude saves it into the pages as `WEBHOOK_URL`.
2. Claude sends one sample lead to that URL so GHL can learn the fields. Pick it as the mapping reference.
3. **Create Contact**: first name, last name, email, phone from `{{inboundWebhookRequest.<key>}}`.
4. Alert the setter: Internal Notification (SMS), starting with `{{inboundWebhookRequest.alertLabel}}`, then name, phone and answers.
5. Alert the team: Slack action, or an email notification.
6. **If/Else** on `qualified` equals `yes`. Add tag `<slug>-optin-qualified` on yes, `<slug>-optin-unqualified` on no.
7. **Create opportunity** (not `Create/update opportunity`): client's sales pipeline, stage `New Lead`, last action.
8. Save, then switch the workflow to **Publish**. Publish the workflow before the pages, or leads post into a draft and nothing runs.

## Payload keys the page sends
`firstName`, `lastName`, `email`, `phone`, one key per survey question, `qualified`, `alertLabel`, `consent`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, `fbclid`, `fbc`, `fbp`, `source`, `page`, `submittedAt`.

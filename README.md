# optin-funnel-launch

A [Claude Code](https://claude.com/claude-code) skill that walks you through launching an opt-in call funnel for a business funding client in about 48 hours:

Meta ads -> GoHighLevel landing page (video + short survey + consent) -> webhook -> contact, opportunity and setter alert -> qualified or unqualified page -> setter calls in 5 minutes.

Claude writes the copy, fills the 3 pages, builds or walks you through the GHL workflow, runs the QA checks, and gives you one step at a time. **Claude never touches Meta Ads Manager.** You do every click there.

## Before you start
- Claude Code installed and signed in
- Python 3.8 or newer
- Access to the client's GoHighLevel sub-account
- A Meta pixel on the client's ad account
- Free [Microsoft Clarity](https://clarity.microsoft.com) and [PostHog](https://posthog.com) projects
- The client's video on Vimeo

## Install
```bash
git clone https://github.com/Icarus-312/optin-funnel-launch.git ~/.claude/skills/optin-funnel-launch
~/.claude/skills/optin-funnel-launch/install.sh
```
Windows: run these in Git Bash or WSL.

If someone sent you a `funding-copy-proven.md` file, put it here:
```
~/.claude/skills/optin-funnel-launch/local/funding-copy-proven.md
```
The `local/` folder is yours. Updates never touch it, and it is never published.

## Use
Open Claude Code and run:
```
/optin-funnel-launch <client name>
```
Answer the intake questions. Claude creates `~/optin-funnels/<client>/` with a project state file, the pages and the ad spec, then gives you the first step. Run the same command later to pick up where you stopped.

## Update
```bash
git -C ~/.claude/skills/optin-funnel-launch pull
```

## Your own additions
Create `local/local.md` to override paths or add your own steps. Claude reads it first.

## What this skill can access
- Writes to `~/optin-funnels/<client>/` and `~/.config/trackers/<client>/` (your client's GHL token, readable only by you).
- Calls the GoHighLevel API with that token. The QA script only reads. Claude makes changes while building.
- The published pages send leads to the client's GHL webhook and load the Meta pixel, Clarity, PostHog, Google Fonts, Vimeo and optionally Wistia, using the IDs you provide.
- `make_copy_sheet.py` copies a file to another computer over `scp` only if you pass `--to`.

## Your responsibility
Use only claims your client confirmed in writing. You are responsible for ad policy, consent and advertising law for each client. The templates cover business funding. They do not cover credit repair.

## Troubleshooting
| Problem | Fix |
|---|---|
| `/optin-funnel-launch` does not appear | Restart Claude Code |
| QA says `posthog` or `clarity` missing | Give Claude the project IDs and republish the page |
| QA says `no_unfilled_tokens` failed | A `{{...}}` blank is still in the page |
| Leads submit but no contact appears | The GHL workflow is saved as a draft. Publish it |
| A page edit does not show | In GHL, click the page **Publish**, not only Save |

#!/usr/bin/env python3
"""Independent QA gates for an opt-in call funnel. Read only.

Catches the misses builders have signed off on before:
  - pages live without PostHog / Clarity
  - leads landing with zero or duplicate opportunities

Usage:
  qa_gates.py pages <base_url> [path ...]      # default /apply, /apply-qualified, /apply-unqualified
  qa_gates.py leads <slug> [name_query=TEST]   # every contact matching the query has exactly 1 opportunity
  qa_gates.py demo                             # offline self-check of the page rules

Exit code 0 = all PASS, 1 = any FAIL.
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

UA = "optin-funnel-qa/1.0"
PAGES = ["/apply", "/apply-qualified", "/apply-unqualified"]
GHL = "https://services.leadconnectorhq.com"


def page_checks(html):
    """Return {check: bool} for one page's HTML."""
    return {
        "posthog": "posthog.init" in html,
        "clarity": "clarity.ms" in html,
        "no_unfilled_tokens": "{{" not in html,
    }


def fetch(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read().decode("utf-8", "replace")


def run_pages(base, paths=None):
    if not base.startswith(("https://", "http://")):
        print(f"FAIL base url must start with https://: {base}")
        return False
    ok = True
    for path in paths or PAGES:
        url = base.rstrip("/") + path
        try:
            status, html = fetch(url)
        except Exception as e:  # noqa: BLE001 - report any fetch failure as FAIL
            print(f"FAIL {url} fetch error: {e}")
            ok = False
            continue
        checks = {"http_200": status == 200, **page_checks(html)}
        bad = [k for k, v in checks.items() if not v]
        print(f"{'PASS' if not bad else 'FAIL'} {url}" + (f" missing: {', '.join(bad)}" if bad else ""))
        ok &= not bad
    return ok


def ghl_get(path, token, params):
    url = f"{GHL}{path}?{urllib.parse.urlencode(params)}"
    _, body = fetch(url, {"Authorization": f"Bearer {token}", "Version": "2021-07-28", "Accept": "application/json"})
    return json.loads(body)


def run_leads(slug, query="TEST"):
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", slug):
        print(f"FAIL bad slug: {slug}")
        return False
    base = os.path.expanduser(f"~/.config/trackers/{slug}")
    token = open(f"{base}/ghl-token").read().strip()
    loc = open(f"{base}/ghl-location").read().strip()
    contacts = ghl_get("/contacts/", token, {"locationId": loc, "query": query, "limit": 50}).get("contacts", [])
    if not contacts:
        print(f"FAIL no contacts match '{query}' in {slug}")
        return False
    ok = True
    for c in contacts:
        name = f"{c.get('firstName') or ''} {c.get('lastName') or ''}".strip() or c["id"]
        opps = ghl_get("/opportunities/search", token, {"location_id": loc, "contact_id": c["id"]}).get("opportunities", [])
        n = len(opps)
        stage_info = ", ".join(f"{o.get('pipelineId')}/{o.get('pipelineStageId')}" for o in opps)
        good = n == 1
        print(f"{'PASS' if good else 'FAIL'} {name}: {n} opportunit{'y' if n == 1 else 'ies'}" + (f" ({stage_info})" if opps else ""))
        ok &= good
    return ok


def demo():
    good = '<script>posthog.init("x")</script><script src="https://www.clarity.ms/tag/y"></script>'
    assert all(page_checks(good).values())
    stripped = "<h1>Apply</h1>"  # a template with no tracking
    assert page_checks(stripped) == {"posthog": False, "clarity": False, "no_unfilled_tokens": True}
    assert page_checks(good + "{{CTA}}")["no_unfilled_tokens"] is False
    print("demo: all checks behave")
    return True


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in {"pages", "leads", "demo"}:
        print(__doc__)
        sys.exit(2)
    if a[0] == "pages":
        sys.exit(0 if run_pages(a[1], a[2:]) else 1)
    if a[0] == "leads":
        sys.exit(0 if run_leads(a[1], a[2] if len(a) > 2 else "TEST") else 1)
    sys.exit(0 if demo() else 1)

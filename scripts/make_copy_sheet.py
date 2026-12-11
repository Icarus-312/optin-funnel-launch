#!/usr/bin/env python3
"""Build a click-to-copy HTML sheet for the shared Meta ad copy.

Why: you paste the 5 primary texts and 5 headlines into Ads Manager by hand.
Copying long paragraphs out of a terminal code block adds hard line breaks and is slow.
The sheet gives every text, headline and ad setting its own Copy button (2026-11-29).

Usage:
  make_copy_sheet.py COPY_FILE --out ~/dev/<slug>-optin-ghl/copy-sheet.html \
      [--head "Headline override" ...] [--extra "Label=Value" ...] [--name "AD_NAME" ...] [--title "..."] \
      [--to user@host:Downloads/]

COPY_FILE is either
  - markdown: "## Variation N, angle: NAME" blocks, each with a
    "Headline: ..." line and a "Primary text: ..." line, or
  - JSON: {"texts":[{"label":"...","value":"..."}], "heads":[{"label":"...","value":"..."}]}
--head (repeatable) replaces the parsed headlines, use it when headlines changed after review.
--name (repeatable) adds an "Ad names" section, one Copy button per ad name, for renaming duplicates.
--extra (repeatable) adds an "Ad settings" card, for example the CTA, URL, display link, UTM string.
--to scp's the finished file to another computer, if Ads Manager runs there. Leave it out to open the file locally.

Exit 1 on: not exactly 5 texts and 5 headlines, a headline of 40+ characters, an em or en dash.
Long primary texts (over 700 characters) only warn.
"""
import argparse
import json
import re
import subprocess
import sys
from html import escape
from pathlib import Path

TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--ink:#14171f;--mute:#5b6372;--line:#d9dde5;--acc:#1b66d6;--ok:#17803d}
@media(prefers-color-scheme:dark){:root{--bg:#10131a;--card:#181c26;--ink:#eef0f5;--mute:#9aa3b5;--line:#2b3140;--acc:#6aa5ff;--ok:#4cc27a}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
main{max-width:860px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:22px;margin:0 0 4px}h2{font-size:18px;margin:32px 0 10px}
p.sub{margin:0 0 8px;color:var(--mute)}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin:0 0 12px}
.row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:8px}
.lbl{font-weight:600}.cnt{color:var(--mute);font-size:13px;font-weight:400;margin-left:8px}
textarea{width:100%;box-sizing:border-box;border:1px solid var(--line);border-radius:8px;background:transparent;color:var(--ink);font:inherit;padding:10px;resize:none;overflow:hidden}
button{font:inherit;font-weight:700;min-width:120px;padding:10px 18px;border-radius:8px;border:0;background:var(--acc);color:#fff;cursor:pointer}
@media(prefers-color-scheme:dark){button{color:#0b0e14}}
button.done{background:var(--ok);color:#fff}
</style></head><body><main>
<h1>__TITLE__</h1>
<p class="sub">Click Copy, click into the Ads Manager box, paste (Cmd+V on Mac, Ctrl+V elsewhere). One item at a time. The text has no line breaks added.</p>
<div id="app"></div>
</main>
<script>
var DATA = __DATA__;
function copy(ta, btn){
  var txt = ta.value, ok = function(){ btn.textContent='Copied'; btn.classList.add('done');
    setTimeout(function(){btn.textContent='Copy';btn.classList.remove('done');},1600); };
  function fallback(){ ta.focus(); ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){ btn.textContent='Select + Ctrl+C'; } }
  if(navigator.clipboard && window.isSecureContext){ navigator.clipboard.writeText(txt).then(ok, fallback); } else { fallback(); }
}
function section(title, sub, items){
  if(!items.length){ return; }
  var app=document.getElementById('app'), h=document.createElement('h2'); h.textContent=title; app.appendChild(h);
  if(sub){var p=document.createElement('p');p.className='sub';p.textContent=sub;app.appendChild(p);}
  items.forEach(function(it){
    var card=document.createElement('div'); card.className='card';
    var row=document.createElement('div'); row.className='row';
    var l=document.createElement('span'); l.className='lbl'; l.textContent=it.label;
    var c=document.createElement('span'); c.className='cnt'; c.textContent=it.value.length+' characters'; l.appendChild(c);
    var b=document.createElement('button'); b.type='button'; b.textContent='Copy';
    row.appendChild(l); row.appendChild(b);
    var ta=document.createElement('textarea'); ta.readOnly=true; ta.value=it.value;
    b.addEventListener('click', function(){ copy(ta,b); });
    ta.addEventListener('focus', function(){ ta.select(); });
    card.appendChild(row); card.appendChild(ta); app.appendChild(card);
    ta.style.height='auto'; ta.style.height=(ta.scrollHeight+4)+'px';
  });
}
section('Primary texts (5)', 'Paste text 1 in the box, then Add another option for each next one.', DATA.texts);
section('Headlines (5)', 'Same idea: first in the box, Add another option for the rest.', DATA.heads);
section('Ad settings', 'CTA, URL, display link and UTM string for every ad.', DATA.extras);
section('Ad names', 'Rename each duplicate to its name, then swap in its two videos.', DATA.names || []);
window.addEventListener('resize', function(){ document.querySelectorAll('textarea').forEach(function(t){t.style.height='auto';t.style.height=(t.scrollHeight+4)+'px';}); });
</script></body></html>
"""


def die(msg):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(1)


def parse_markdown(text):
    angles = re.findall(r"^## Variation \d+, angle: (.+)$", text, flags=re.M)
    texts = re.findall(r"^Primary text: (.+)$", text, flags=re.M)
    heads = re.findall(r"^Headline: (.+)$", text, flags=re.M)
    t = [{"label": "Primary text %d%s" % (i + 1, " (%s)" % angles[i] if i < len(angles) else ""), "value": v}
         for i, v in enumerate(texts)]
    h = [{"label": "Headline %d" % (i + 1), "value": v} for i, v in enumerate(heads)]
    return t, h


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("copy_file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--head", action="append", default=[])
    ap.add_argument("--extra", action="append", default=[])
    ap.add_argument("--name", action="append", default=[], help="ad name for the Ad names section (repeatable, in build order)")
    ap.add_argument("--title", default="Ad copy paste sheet")
    ap.add_argument("--to", default="")
    a = ap.parse_args()

    src = Path(a.copy_file).expanduser()
    raw = src.read_text(encoding="utf-8")
    if src.suffix == ".json":
        d = json.loads(raw)
        texts, heads = d["texts"], d["heads"]
    else:
        texts, heads = parse_markdown(raw)
    if a.head:
        heads = [{"label": "Headline %d" % (i + 1), "value": v} for i, v in enumerate(a.head)]

    extras = []
    for e in a.extra:
        if "=" not in e:
            die("--extra needs Label=Value, got: " + e)
        label, value = e.split("=", 1)
        extras.append({"label": label.strip(), "value": value.strip()})

    if len(texts) != 5 or len(heads) != 5:
        die("need exactly 5 primary texts and 5 headlines, got %d and %d" % (len(texts), len(heads)))
    for h in heads:
        if len(h["value"]) >= 40:
            die("headline is %d characters, must be under 40: %s" % (len(h["value"]), h["value"]))
    for item in texts + heads + extras:
        if "—" in item["value"] or "–" in item["value"]:
            die("em or en dash found in: " + item["label"])
    for t in texts:
        if len(t["value"]) > 700:
            print("WARN: %s is %d characters (skill target is about 600)" % (t["label"], len(t["value"])))

    names = [{"label": "Ad %d" % (i + 1), "value": n} for i, n in enumerate(a.name)]
    # escape "<" so copy text can never close the <script> block
    data = json.dumps({"texts": texts, "heads": heads, "extras": extras, "names": names}).replace("<", "\\u003c")
    html = TEMPLATE.replace("__TITLE__", escape(a.title)).replace("__DATA__", data)
    out = Path(a.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote %s (%d texts, %d headlines, %d settings)" % (out, len(texts), len(heads), len(extras)))

    if a.to:
        r = subprocess.run(["scp", "-q", "--", str(out), a.to], capture_output=True, text=True)
        if r.returncode != 0:
            die("scp failed: " + r.stderr.strip())
        print("sent to " + a.to + out.name)


if __name__ == "__main__":
    main()

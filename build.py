#!/usr/bin/env python3
"""Put the recorded example runs (recordings/*.json) into index.html.

    python3 build.py

index.html is the page itself; this only rewrites its one RECORDINGS line, so
run it after changing a recording. Opened outside Claude, the page replays these
for the four example clients; inside Claude the staff run live and ignore them.
"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent
rec = {p.stem: json.loads(p.read_text()) for p in sorted((ROOT / "recordings").glob("*.json"))}
blob = json.dumps(rec, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
page = ROOT / "index.html"
text = page.read_text()
new, n = re.subn(r"  var RECORDINGS = .*; /\*RECORDINGS\*/", lambda m: "  var RECORDINGS = " + blob + "; /*RECORDINGS*/", text)
assert n == 1, "RECORDINGS line not found"
page.write_text(new)
print("Recordings in the page:", ", ".join(rec) or "none")

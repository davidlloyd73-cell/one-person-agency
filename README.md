# One-person ad agency

A single web page: a one-person advertising agency where AI specialists do
every job. You fill in a client brief; an account director, strategist,
creative director, copywriter, art director, media planner and compliance
checker each produce their part of the campaign. The page shows the ad copy
with character counts against each channel's limits, and a cost sheet.

**Recorded demo (no account needed):** https://davidlloyd73-cell.github.io/one-person-agency/

**Live version in Claude (the staff really run, on any brief):** https://claude.ai/artifact/CLWQPsJ8XQHJX2FRNiRf3t
You need to be signed in to Claude, and the staff use your own Claude allowance.

On this website the staff cannot work live, so the page replays recordings made
earlier for its four example clients (all made up). Opened inside Claude, the
same page runs the staff live on any brief.

- `index.html` is the whole page.
- `recordings/` holds the recorded runs; `python3 build.py` puts them into the page.

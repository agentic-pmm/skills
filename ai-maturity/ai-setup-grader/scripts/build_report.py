#!/usr/bin/env python3
"""Score an answers file and build the AI Setup Grader's files.

Run: python3 scripts/build_report.py <answers.json> [--out <report.html>] [--check]
Writes, next to the report: the CFO email (cfo-email.html), the point-by-point
grading of the agent when one was pasted (agent-grading.html), and a PDF of the
report when a browser or a PDF library is found on the machine.
Prints: a JSON summary (total, verdict, parts, the executive summary, the recommendations
to start with, the next step, the follow-up line, the files), or one line per failure starting "FAILS:" and exit code 1.
With --check it scores and checks the answers file and writes no file.

The fixed text comes from assets/report-text.json. The same answers file always
gives the same score and the same report. Standard Python 3 only.
"""
import argparse
import datetime
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
TEXT_FILE = HERE.parent / "assets" / "report-text.json"
BAND_COLOR = {"red": "#C2432A", "amber": "#c98a12", "green": "#2F7D5B"}
PRIORITIES = ("must", "should", "nice")
PRIORITY_BAND = {"must": "red", "should": "amber", "nice": "green"}


def norm(s):
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def half_up(x):
    return int(x + 0.5)


def band(score):
    return "red" if score < 8 else ("amber" if score < 15 else "green")


def pair_band(total):  # two answers, 0 to 4
    return "red" if total <= 1 else ("amber" if total <= 3 else "green")


def load(path, failures):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        failures.append("cannot read %s: %s" % (path, e))
        return None


def check(data, T, base, failures):
    for k in ("first_name", "company", "job_title"):
        if not str(data.get(k, "")).strip():
            failures.append("%s is missing" % k)
    ans = data.get("answers", {})
    for q in T["questions"]:
        if ans.get(q) not in (0, 1, 2):
            failures.append("answer %s is missing or not 0, 1 or 2" % q)
    for q in ans:
        if q not in T["questions"]:
            failures.append("answer %s is not a question of the scorecard" % q)
    qual = data.get("quality", {})
    mode = qual.get("mode")
    if mode == "fallback":
        if qual.get("answer") not in (0, 1, 2):
            failures.append("the fallback answer is missing or not 0, 1 or 2")
    elif mode == "agent":
        text = ""
        f = qual.get("agent_text_file")
        if not f:
            failures.append("quality.agent_text_file is missing")
        else:
            p = pathlib.Path(f)
            p = p if p.is_absolute() else base / p
            try:
                text = p.read_text(encoding="utf-8")
            except OSError as e:
                failures.append("cannot read the agent's text %s: %s" % (p, e))
        pts = {str(p.get("point")): p for p in qual.get("points", [])}
        for n in T["points"]:
            if n not in pts:
                failures.append("point %s of the standard has no judgment" % n)
                continue
            p = pts[n]
            if p.get("met") not in (True, False):
                failures.append("point %s: met must be true or false" % n)
            q = str(p.get("quote", "")).strip()
            if p.get("met") is True and not q:
                failures.append("point %s is judged met and has no quote" % n)
            if q and text and norm(q) not in norm(text):
                failures.append("point %s: the quote is not in the agent's text word for word: \"%s\"" % (n, q[:80]))
            r = p.get("reason")
            if r is not None and len(str(r).split()) > 40:
                failures.append("point %s: the reason is longer than 40 words" % n)
        if len(qual.get("points", [])) != len(T["points"]):
            failures.append("quality.points must hold exactly %d judgments" % len(T["points"]))
    else:
        failures.append('quality.mode must be "agent" or "fallback"')
    uf = data.get("usage_fit")
    if uf not in (0, 1, 2, 3):
        failures.append("usage_fit is missing or not 0, 1, 2 or 3")
    C, cs = T["claude_setup"], data.get("claude_setup") or {}
    plans = cs.get("plans")
    if not isinstance(plans, list) or not plans or any(x not in C["plans"]["options"] for x in plans):
        failures.append("claude_setup.plans must list one or more of: %s" % ", ".join(C["plans"]["options"]))
    for k in ("where", "store", "method"):
        if cs.get(k) not in (0, 1, 2):
            failures.append("claude_setup.%s is missing or not 0, 1 or 2" % k)
    allowed = set(T["questions"]) | {"fallback", "quality", "usage_fit", "plans", "where", "store", "method"}
    notes = data.get("notes") or {}
    if not isinstance(notes, dict):
        failures.append("notes must be a set of question and note pairs")
    else:
        for k, v in notes.items():
            if k not in allowed:
                failures.append("note %s belongs to no question" % k)
            if not isinstance(v, str):
                failures.append("note %s must be text" % k)
    fills = data.get("email_fills") or {}
    for k in fills:
        if k not in T["email"]["blanks"]:
            failures.append("email_fills.%s is not a blank of the CFO email" % k)
    sc = data.get("skills_count")
    if sc is not None and not (isinstance(sc, int) and sc >= 0):
        failures.append("skills_count must be a whole number or left out")


def score(data, T):
    ans = data["answers"]
    qual = data["quality"]
    parts = []
    for part in T["parts"]:
        key = part["key"]
        items = []  # (value, order, kind, id)
        if key == "quality":
            if qual["mode"] == "agent":
                pts = sorted(qual["points"], key=lambda p: int(p["point"]))
                met = sum(1 for p in pts if p["met"])
                s = half_up(met * 20 / 11)
                for i, p in enumerate(pts):
                    items.append((2 if p["met"] else 0, i, "point", str(p["point"])))
            else:
                s = half_up(qual["answer"] * 20 / 2)
                items.append((qual["answer"], 0, "fallback", "fallback"))
        else:
            qs = part["questions"]
            extra = [(T["usage_fit"]["points"][data["usage_fit"]], "usage", "usage_fit")] if key == "inventory" else []
            if key == "operating":
                extra = [(setup_item(T, data, k)[0], "setup", k) for k in T["claude_setup"]["scored"]]
            s = half_up((sum(ans[q] for q in qs) + sum(x[0] for x in extra)) * 20 / (2 * (len(qs) + len(extra))))
            for i, q in enumerate(qs):
                items.append((ans[q], i, "question", q))
            for j, (v, kind, ident) in enumerate(extra):
                items.append((v, len(qs) + j, kind, ident))
        parts.append({"key": key, "name": part["name"], "score": s, "band": band(s), "items": items})
    total = sum(p["score"] for p in parts)
    verdict = next(v for v in T["verdicts"] if v["min"] <= total <= v["max"])
    order = sorted(range(len(parts)), key=lambda i: (parts[i]["score"], i))
    recs = []
    for i in order:
        part = parts[i]
        if part["key"] == "quality" and qual["mode"] == "agent":
            still_open = sum(1 for p in qual["points"] if not p["met"])
            if still_open:
                R = T["quality_rec"]
                name = str(qual.get("agent_name") or "").strip()
                text = (R["text"].replace("{agent}", name) if name else R["text_noname"]).replace("{open}", str(still_open))
                recs.append({"id": "quality", "part": part["name"], "text": text, "impact": R["impact"], "who": R["who"], "settle": R["settle"],
                             "priority": {"red": "must", "amber": "should", "green": "nice"}[part["band"]], "grading": True})
            continue
        for value, _, kind, ident in sorted(x for x in part["items"] if x[0] < 2):
            if kind == "usage":
                U, opt = T["usage_fit"], data["usage_fit"]
                recs.append({"id": ident, "part": part["name"], "text": U["fix"][opt], "impact": U["impact"][opt], "who": U["who"],
                             "settle": U["settle"], "priority": "should" if value == 0 else "nice", "grading": False})
                continue
            if kind == "setup":
                src = setup_item(T, data, ident)[1]
                recs.append({"id": ident, "part": part["name"], "text": src["if0"] if value == 0 else src["if1"], "impact": src["impact"],
                             "who": src["who"], "settle": src["settle"], "priority": "should" if value == 0 else "nice", "grading": False})
                continue
            src = T["fallback"] if kind == "fallback" else T["questions"][ident]
            first = kind == "fallback" or src.get("foundation")
            priority = "must" if src.get("always_must") else ("must" if first else "should") if value == 0 else ("should" if first else "nice")
            recs.append({"id": ident, "part": part["name"], "text": fix_text(T, kind, ident, value), "impact": src["impact"],
                         "who": src["who"], "settle": src["settle"], "priority": priority, "grading": False})
    recs.sort(key=lambda r: PRIORITIES.index(r["priority"]))
    for n, r in enumerate(recs, 1):
        r["n"] = n
    return parts, total, verdict, recs


def summary_lines(T, parts, recs):
    """The executive summary: the lines, the priority to start with, and its recommendations."""
    X = T["exec"]
    hi = max(parts, key=lambda p: p["score"])
    lo = min(parts, key=lambda p: p["score"])
    if hi["score"] == lo["score"]:
        lines = [X["level"].replace("{score}", str(hi["score"]))]
    else:
        lines = [X["range"].replace("{hi}", hi["name"]).replace("{hi_score}", str(hi["score"])).replace("{lo}", lo["name"]).replace("{lo_score}", str(lo["score"]))]
    red = [p["name"] for p in parts if p["band"] == "red"]
    lines.append(X["red"].replace("{parts}", ", ".join(red)) if red else X["no_red"])
    if not recs:
        return lines + [T["no_recs"]], None, []
    line = X["count"].replace("{n}", str(len(recs)))
    for k in PRIORITIES:
        line = line.replace("{%s}" % k, str(sum(1 for r in recs if r["priority"] == k)))
    lines.append(line)
    line = X["impact"]
    for k in T["impacts"]:
        line = line.replace("{%s}" % k, str(sum(1 for r in recs if k in r["impact"])))
    lines.append(line)
    lead = next(k for k in PRIORITIES if any(r["priority"] == k for r in recs))
    return lines, lead, [r for r in recs if r["priority"] == lead]


def fix_text(T, kind, ident, value):
    if kind == "point":
        return T["points"][ident]["fix"]
    src = T["fallback"] if kind == "fallback" else T["questions"][ident]
    return src["if0"] if value == 0 else src["if1"]


def e(s):
    return html.escape(str(s), quote=True)


CSS = """
:root{--ink:#221811;--mute:#665B53;--line:#DED6C9;--soft:#EDE7DB;--paper:#FAF6EE;--card:#FFFDFA;--accent:#584DFE;--tint:#ECEAFC;--blush:#FFDEDF}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 "Work Sans",system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
.page{max-width:880px;margin:0 auto;padding:64px 40px;border-bottom:1px solid var(--line);page-break-after:always}
.page:first-of-type{border-top:5px solid var(--accent)}
.page:last-of-type{border-bottom:0;page-break-after:auto}
h1,h2,h3{font-weight:600;line-height:1.2;margin:0;letter-spacing:-.02em}
h1{font-size:38px;margin-bottom:10px} h2{font-size:28px;margin-bottom:18px} h3{font-size:19px;margin:36px 0 10px;letter-spacing:-.01em}
p{margin:0 0 14px;max-width:72ch} a{color:var(--accent);text-underline-offset:2px}
.eyebrow{font-size:12px;font-weight:500;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-bottom:14px}
.meta{color:var(--mute);margin-bottom:32px}
.hero{display:flex;gap:28px;align-items:center;margin:8px 0 28px;flex-wrap:wrap}
.score{font-size:92px;line-height:1;font-weight:600;letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.score small{display:block;font-size:14px;line-height:1.4;font-weight:400;letter-spacing:0;color:var(--mute);margin-top:6px}
.verdict{flex:1;min-width:260px}
.verdict b{display:inline-block;font-size:22px;font-weight:600;margin-top:2px}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;color:#fff;font-size:11.5px;font-weight:600;letter-spacing:.05em;text-transform:uppercase;vertical-align:middle;white-space:nowrap}
.rec{display:grid;grid-template-columns:38px 1fr;gap:6px} .rec .n{font-size:22px;font-weight:600;color:var(--accent);font-variant-numeric:tabular-nums} .rec dl{margin:10px 0 0;display:grid;grid-template-columns:120px 1fr;gap:4px 12px;font-size:14px;line-height:1.5} .rec dt{color:var(--mute)} .rec dd{margin:0}
.item{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:12px 0}
.item p{max-width:none} .item .q{color:var(--mute);font-size:14px} .item .fix{font-size:17px;font-weight:600;line-height:1.4;margin:2px 0 6px}
.item .sits{font-size:13px;color:var(--mute)}
blockquote{margin:8px 0 0;padding:6px 12px;border-left:3px solid var(--blush);color:#4a3f37;font-size:.95em}
ul.ok{padding-left:20px} ul.ok li{margin:6px 0}
.note{color:var(--mute);font-size:14px;line-height:1.55}
.howto{background:var(--tint);border-radius:12px;padding:14px 18px;font-size:14.5px;margin:10px 0 16px} .howto b{color:var(--accent);font-weight:600} .howto p{margin:4px 0 0;max-width:none}
svg{max-width:100%;height:auto;margin:12px 0}
table{border-collapse:separate;border-spacing:0;width:100%;margin:12px 0 10px;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
th,td{border-bottom:1px solid var(--soft);padding:12px 14px;text-align:left;vertical-align:top;font-size:14.5px;line-height:1.5}
tr:last-child td{border-bottom:0}
th{background:#F3EEE4;font-weight:600;font-size:12.5px;letter-spacing:.03em;color:var(--mute);border-bottom:1px solid var(--line)}
td:first-child{white-space:nowrap} .levels td:first-child,.wrapfirst td:first-child{white-space:normal}
.pr{display:inline-block;font-weight:600} .pr-must{color:#B03A1E} .pr-should{color:#9A6A08} .pr-nice{color:#2A6E50} .prn{color:var(--mute);font-variant-numeric:tabular-nums}
.item table{border:0;background:none} .item table th{width:30%;background:none;font-size:14px;letter-spacing:0;border-bottom:1px solid var(--soft)}
.levels{table-layout:fixed}.levels th:first-child,.levels td:first-child{width:19%}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px} @media(max-width:640px){.two{grid-template-columns:1fr}.page{padding:40px 20px}h1{font-size:30px}td:first-child{white-space:normal}}
.memo{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:28px 30px}
.memo p{margin:8px 0} .memo ul,.memo ol{margin:6px 0 12px;padding-left:22px}
.foot{color:var(--mute);font-size:13px;margin-top:28px}
@page{size:A4;margin:14mm 13mm}
@media print{body{background:#fff;font-size:13.5px}.page{border:0;padding:0;max-width:none}.page:first-of-type{border-top:0}
tr,.item,.rec,svg,.howto,.two,.keep{break-inside:avoid;page-break-inside:avoid}
h1,h2,h3,.eyebrow,.note,.meta{break-after:avoid;page-break-after:avoid}
h1{font-size:30px}h2{font-size:24px}.meta{margin-bottom:14px}.hero{margin:0 0 12px}.score{font-size:68px}h3{margin:20px 0 8px}
th,td{font-size:12.5px;line-height:1.45;padding:6px 9px}th{font-size:11px}blockquote{margin-top:5px;padding:3px 10px}svg{margin:6px 0}p{orphans:3;widows:3;max-width:none}.newpage{break-before:page;page-break-before:always;margin-top:0}}
"""


def pill(b, label=None):
    return '<span class="pill" style="background:%s">%s</span>' % (BAND_COLOR[b], e(label or b))


def diagram(T, st, parts):
    """The setup, left to right, with the score of each of the five parts on it."""
    D, S = T["setup"]["drawing"], T["setup"]
    by = {x["key"]: x for x in parts}
    score = lambda x: "%d / 20 · %s" % (x["score"], x["band"])
    left, bw, gap, top, bh, wide = 24, 130, 15.5, 96, 152, 712
    bx = lambda i: left + i * (bw + gap)
    out = ['<svg viewBox="0 0 760 452" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg" font-family="Work Sans,-apple-system,Helvetica,Arial,sans-serif" font-size="11">' % e(D["title"])]
    out.append('<text x="%d" y="28" font-size="15" font-weight="600" fill="#221811">%s</text><text x="%d" y="48" fill="#665B53">%s</text>' % (left, e(D["title"]), left, e(D["note"])))
    k = by["knowledge"]
    kc = BAND_COLOR[k["band"]]
    out.append('<path d="M%.1f %d V84 H%.1f V%d" fill="none" stroke="%s" stroke-width="2"/>' % (bx(1), top, bx(2) + bw, top, kc))
    out.append('<text x="%.1f" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#221811">%s: %s</text>' % ((bx(1) + bx(2) + bw) / 2, e(k["name"]), e(score(k))))
    status = {"truth": S["status"][st["truth"]], "hub": S["status"][st["hub"]], "agents": "%s: %s" % (by["quality"]["name"], score(by["quality"]))}
    for i, box in enumerate(D["boxes"]):
        x, b = bx(i), st.get(box["key"])
        out.append('<rect x="%.1f" y="%d" width="%d" height="%d" rx="8" fill="#fff" stroke="%s" stroke-width="%s"/>' % (x, top, bw, bh, BAND_COLOR[b] if b else "#bdb7ab", "2.5" if b else "1.25"))
        for j, line in enumerate(box["name"]):
            out.append('<text x="%.1f" y="%d" font-size="12.5" font-weight="700" fill="#221811">%s</text>' % (x + 10, top + 22 + j * 16, e(line)))
        out.append('<text x="%.1f" y="%d" font-size="10.5" fill="#665B53">%s</text>' % (x + 10, top + 54, e(box["tag"])))
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#DED6C9"/>' % (x + 10, top + 62, x + bw - 10, top + 62))
        for j, line in enumerate(box["lines"]):
            out.append('<text x="%.1f" y="%d" fill="#221811">%s</text>' % (x + 10, top + 79 + j * 15, e(line)))
        if box["key"] in status:
            out.append('<text x="%.1f" y="%d" font-weight="700" fill="#221811">%s</text>' % (x + 10, top + 143, e(status[box["key"]])))
        if i < len(D["boxes"]) - 1:
            ax, ay = x + bw, top + bh / 2
            out.append('<line x1="%.1f" y1="%.0f" x2="%.1f" y2="%.0f" stroke="#665B53" stroke-width="1.5"/>' % (ax + 2, ay, ax + gap - 5, ay))
            out.append('<polygon points="%.1f,%.0f %.1f,%.0f %.1f,%.0f" fill="#665B53"/>' % (ax + gap - 1, ay, ax + gap - 7, ay - 4, ax + gap - 7, ay + 4))
    for i, key in enumerate(("operating", "inventory", "impact")):
        x, y = by[key], 270 + i * 58
        out.append('<rect x="%d" y="%d" width="%d" height="48" rx="8" fill="#fff" stroke="%s" stroke-width="2.5"/>' % (left, y, wide, BAND_COLOR[x["band"]]))
        out.append('<text x="%d" y="%d" font-size="12.5" font-weight="700" fill="#221811">%s</text>' % (left + 14, y + 20, e(x["name"])))
        out.append('<text x="%d" y="%d" text-anchor="end" font-size="12" font-weight="700" fill="#221811">%s</text>' % (left + wide - 14, y + 20, e(score(x))))
        out.append('<text x="%d" y="%d" fill="#221811">%s</text>' % (left + 14, y + 38, e(D["bars"][key])))
    out.append("</svg>")
    return "".join(out)


def wrap(text, width):
    lines, cur = [], ""
    for word in str(text).split():
        if cur and len(cur) + 1 + len(word) > width:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    return lines + ([cur] if cur else [])


def lifecycle(T, ans):
    C = T["lifecycle"]
    w, gap, x0, top, h = 118, 14, 8, 14, 96
    out = ['<svg viewBox="0 0 940 150" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg" font-family="Work Sans,-apple-system,Helvetica,Arial,sans-serif">' % e(C["title"])]
    out.append('<defs><marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#665B53"/></marker></defs>')
    for i, step in enumerate(C["steps"]):
        x = x0 + i * (w + gap)
        b = ("red", "amber", "green")[ans[step["q"]]] if step["q"] else None
        out.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#fff" stroke="%s" stroke-width="%s"/>' % (x, top, w, h, BAND_COLOR[b] if b else "#bdb7ab", "3" if b else "1.5"))
        out.append('<text x="%d" y="%d" font-size="12" fill="#665B53">%d</text><text x="%d" y="%d" font-size="14" font-weight="700" fill="#221811">%s</text>' % (x + 10, top + 22, i + 1, x + 24, top + 22, e(step["name"])))
        for j, line in enumerate(wrap(step["text"], 17)):
            out.append('<text x="%d" y="%d" font-size="12" fill="#4a463f">%s</text>' % (x + 10, top + 44 + j * 16, e(line)))
        if b:
            out.append('<circle cx="%d" cy="%d" r="5" fill="%s"/><text x="%d" y="%d" font-size="11" font-weight="700" fill="%s">%s</text>' % (x + 15, top + h - 13, BAND_COLOR[b], x + 25, top + h - 9, BAND_COLOR[b], e(T["setup"]["status"][b])))
        if i < len(C["steps"]) - 1:
            out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#665B53" stroke-width="2" marker-end="url(#b)"/>' % (x + w + 2, top + h // 2, x + w + gap - 2, top + h // 2))
    out.append("</svg>")
    return "".join(out)


def plan_kind(plans):
    shared = any(x in plans for x in ("team", "enterprise"))
    single = any(x in plans for x in ("free", "pro", "max"))
    return "mixed" if shared and single else ("shared" if shared else ("individual" if single else "unknown"))


def setup_item(T, data, k):
    """One scored answer on how the team runs Claude, shaped like a question: its points and its text."""
    C, cs = T["claude_setup"], data["claude_setup"]
    src = dict(C[k])
    if k == "plans":
        kind = plan_kind(cs["plans"])
        value = C[k]["points"][kind]
        src["answer"] = ", ".join(C[k]["options"][x] for x in cs["plans"])
        if kind == "unknown":
            src["if0"] = C[k]["if_unknown"]
    else:
        value = C[k]["points"][cs[k]]
        src["answer"] = C[k]["options"][cs[k]]
        name = str(cs.get("method_name") or "").strip()
        if k == "method" and cs[k] == 2 and name:
            src["answer"] += ": " + name
    return value, src


def setup_map(T, data, company):
    C, cs = T["claude_setup"], data["claude_setup"]
    plans = ", ".join(C["plans"]["options"][x] for x in cs["plans"])
    sat = [(C["plans"]["label"], plans, 20, 16), (C["where"]["label"], C["where"]["options"][cs["where"]], 640, 16),
           (C["store"]["label"], C["store"]["options"][cs["store"]], 20, 196), (C["method"]["label"], C["method"]["options"][cs["method"]] + (": " + str(cs["method_name"]).strip() if cs["method"] == 2 and str(cs.get("method_name") or "").strip() else ""), 640, 196)]
    out = ['<svg viewBox="0 0 940 300" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg" font-family="Work Sans,-apple-system,Helvetica,Arial,sans-serif">' % e(C["title"].replace("{company}", company))]
    for label, value, x, y in sat:
        out.append('<line x1="%d" y1="%d" x2="470" y2="150" stroke="#bdb7ab" stroke-width="2"/>' % (x + 140, y + 44))
    for label, value, x, y in sat:
        out.append('<rect x="%d" y="%d" width="280" height="88" rx="10" fill="#fff" stroke="#bdb7ab" stroke-width="1.5"/>' % (x, y))
        out.append('<text x="%d" y="%d" font-size="12" fill="#665B53">%s</text>' % (x + 14, y + 24, e(label.upper())))
        for j, line in enumerate(wrap(value, 36)[:3]):
            out.append('<text x="%d" y="%d" font-size="14" font-weight="700" fill="#221811">%s</text>' % (x + 14, y + 46 + j * 18, e(line)))
    out.append('<rect x="340" y="104" width="260" height="92" rx="12" fill="#221811"/>')
    out.append('<text x="470" y="156" font-size="17" font-weight="700" fill="#fff" text-anchor="middle">%s</text>' % e(C["center"].replace("{company}", company)))
    out.append("</svg>")
    return "".join(out)


def score_chart(T, parts, total, verdict):
    """The overall score and the five parts, each as a bar read against its ranges."""
    O, V = T["page_one"], T["verdicts"]
    x0, w = 190, 530
    title = O["chart_title"].replace("{total}", str(total)).replace("{verdict}", verdict["name"])
    out = ['<svg viewBox="0 0 760 400" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg" font-family="Work Sans,-apple-system,Helvetica,Arial,sans-serif" font-size="12">' % e(title)]
    out.append('<text x="20" y="28" font-size="16" font-weight="700" fill="#221811">%s</text><text x="20" y="50" fill="#665B53">%s</text>' % (e(title), e(O["chart_note"])))
    rows = [(O["overall"], total, 100, [v["min"] for v in V[1:]], ["%s · %d to %d" % (v["name"], v["min"], v["max"]) for v in V], "#221811", True)]
    for x in parts:
        rows.append((x["name"], x["score"], 20, [8, 15], O["bands"], BAND_COLOR[x["band"]], False))
    for i, (name, sc, top, cuts, names, colour, main) in enumerate(rows):
        y = 96 if i == 0 else 196 + (i - 1) * 42
        h = 36 if main else 22
        px = lambda v: x0 + v / top * w
        edges = [0] + cuts + [top]
        if i < 2:
            for j, label in enumerate(names):
                out.append('<text x="%.0f" y="%d" fill="#665B53">%s</text>' % (px(edges[j]) + 4, y - 8, e(label)))
        out.append('<text x="%d" y="%.0f" text-anchor="end" font-size="%d" font-weight="%d" fill="#221811">%s</text>' % (x0 - 12, y + h / 2 + 4, 14 if main else 12, 700 if main else 400, e(name)))
        for j, op in enumerate(("0.5", "0.3", "0.14")):
            out.append('<rect x="%.0f" y="%d" width="%.0f" height="%d" fill="#8a8478" fill-opacity="%s"/>' % (px(edges[j]), y, px(edges[j + 1]) - px(edges[j]), h, op))
        out.append('<rect x="%d" y="%.0f" width="%.0f" height="%.0f" fill="%s"/>' % (x0, y + h / 3, px(sc) - x0, h / 3, colour))
        out.append('<text x="%.0f" y="%.0f" font-weight="700" fill="#221811">%d / %d</text>' % (px(sc) + 8, y + h / 2 + 4, sc, top))
    out.append("</svg>")
    return "".join(out)


def font_css():
    """The brand font, built into the page so the report needs no network. Left out when the file is missing."""
    f = pathlib.Path(__file__).resolve().parent.parent / "assets" / "work-sans-latin.woff2"
    if not f.is_file():
        return ""
    import base64
    return '@font-face{font-family:"Work Sans";font-style:normal;font-weight:400 600;font-display:swap;src:url(data:font/woff2;base64,%s) format("woff2")}' % base64.b64encode(f.read_bytes()).decode("ascii")


def page(title, body):
    return '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s%s</style></head><body>\n%s\n</body></html>\n' % (e(title), font_css(), CSS, body)


def build(data, T, parts, total, verdict, recs):
    L = T["labels"]
    ans, qual = data["answers"], data["quality"]
    first, company, title = (str(data[k]).strip() for k in ("first_name", "company", "job_title"))
    date = data.get("date") or datetime.date.today().isoformat()
    co = lambda s: s.replace("{company}", company)
    is_pmm = any(w in title.lower() for w in T["pmm_title_words"])
    next_step = T["next_step"]["pmm" if is_pmm else "leader"]
    by_key = {p["key"]: p for p in parts}
    notes = {k: v.strip() for k, v in (data.get("notes") or {}).items() if v.strip()}
    note = lambda k: '<blockquote>%s: “%s”</blockquote>' % (e(L["your_note"]), e(notes[k])) if k in notes else ""
    E, G, C = T["email"], T["grading"], T["claude_setup"]
    has_agent = qual["mode"] == "agent"
    P = []

    # page one
    p = ['<section class="page"><div class="eyebrow">%s</div>' % e(L["report_name"])]
    p.append("<h1>%s</h1>" % e(L["opening"].replace("{first_name}", first).replace("{company}", company)))
    p.append('<div class="meta">%s · %s, %s</div>' % (e(date), e(title), e(company)))
    O = T["page_one"]
    p.append('<div class="hero"><div class="score">%d<small>%s</small></div><div class="verdict"><div class="note">%s</div><b>%s</b></div></div>' % (total, e(L["out_of"]), e(O["overall"]), e(verdict["name"])))
    p.append('<h3>%s</h3><div class="howto"><b>%s</b><p>%s</p></div>' % (e(co(O["where_title"])), e(O["howto_title"]), e(O["howto_text"])))
    hi, lo = max(parts, key=lambda x: x["score"]), min(parts, key=lambda x: x["score"])
    reds = sum(1 for x in parts if x["band"] == "red")
    NUM = L["numbers"]
    cap = lambda t: t[:1].upper() + t[1:]
    def why(x):
        hk = "quality_fallback" if x["key"] == "quality" and qual["mode"] == "fallback" else x["key"]
        t = co(T["headlines"][hk][x["band"]])
        return t[:1].lower() + t[1:] if t.startswith(("The ", "Some ", "Most ")) else t
    sits = [co(O["sits"]).replace("{total}", str(total)).replace("{verdict}", verdict["name"]).replace("{short}", verdict["short"]),
            (O["red_count"][0] if reds == 1 else O["red_count"][1].replace("{k}", cap(NUM[reds]))) if reds else O["no_red"],
            O["level"].replace("{score}", str(hi["score"])) if hi["score"] == lo["score"] else O["range"].replace("{hi}", hi["name"]).replace("{hi_score}", str(hi["score"])).replace("{lo}", lo["name"]).replace("{lo_score}", str(lo["score"])).replace("{hi_why}", why(hi)).replace("{lo_why}", why(lo))]
    p.append("<p>%s</p>" % e(" ".join(sits)))
    if total >= 70 and all(x["band"] != "red" for x in parts):
        p.append('<p class="note">%s</p>' % e(T["no_help_needed"]))
    p.append(score_chart(T, parts, total, verdict))
    p.append("@@SETUP@@")
    lines, lead, lead_recs = summary_lines(T, parts, recs)
    PR, IM, RP = T["priorities"], T["impacts"], T["recs_page"]
    links = ['<li><a href="%s">%s</a></li>' % (e(E["file"]), e(L["email_link"]))]
    if has_agent:
        links.append('<li><a href="%s">%s</a></li>' % (e(G["file"]), e(L["grading_link"])))
    p.append('<h3>%s</h3><ul class="ok">%s</ul></section>' % (e(L["files_title"]), "".join(links)))
    P.append("".join(p))

    # the recommendations, in order of priority
    p = ['<section class="page"><div class="eyebrow">%s</div><h2>%s</h2><p>%s</p>' % (e(RP["eyebrow"]), e(co(RP["title"])), e(RP["lead"]))]
    if not recs:
        p.append("<p>%s</p>" % e(T["no_recs"]))
    for k in PRIORITIES:
        group = [r for r in recs if r["priority"] == k]
        if not group:
            continue
        p.append('<h3>%s %s</h3><p class="note">%s</p>' % (pill(PRIORITY_BAND[k], PR[k]), len(group), e(RP["rule"][k])))
        for r in group:
            link = ' <a href="%s">%s</a>' % (e(G["file"]), e(RP["grading_link"])) if r["grading"] else ""
            p.append('<div class="item rec"><div class="n">%d</div><div><div class="fix">%s%s</div><dl><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl></div></div>' % (
                r["n"], e(r["text"]), link, e(RP["part"]), e(r["part"]), e(RP["impact"]), e(", ".join(IM[i] for i in r["impact"])), e(RP["who"]), e(r["who"]), e(RP["settle"]), e(r["settle"])))
    p.append("</section>")
    recs_section = "".join(p)

    # one page per part: each answer next to its recommendation. The full list sits on the recommendations page.
    by_id = {r["id"]: r for r in recs}
    ref = lambda i: '<div class="sits">%s %d · %s</div>' % (e(L["see_rec"]), by_id[i]["n"], e(PR[by_id[i]["priority"]])) if i in by_id else ""
    for n, x in enumerate(parts, 1):
        key = x["key"]
        hkey = "quality_fallback" if key == "quality" and qual["mode"] == "fallback" else key
        p = ['<section class="page"><div class="eyebrow">%d · %s · %d / 20 %s</div>' % (n, e(x["name"]), x["score"], pill(x["band"]))]
        p.append("<h2>%s</h2>" % e(co(T["headlines"][hkey][x["band"]])))
        if key == "quality" and has_agent:
            X = T["quality_context"]
            met = sum(1 for pt in qual["points"] if pt["met"])
            name = '<p class="note">%s: %s</p>' % (e(L["agent_graded"]), e(qual["agent_name"])) if qual.get("agent_name") else ""
            p.append('%s<div class="item"><div class="fix">%s</div><p>%s</p><p><a href="%s">%s</a></p>%s</div>%s</section>' % (
                name, e(G["summary"].replace("{met}", str(met))), e(X["tested"]), e(G["file"]), e(X["link_label"]), ref("quality"), note("quality")))
            P.append("".join(p))
            continue
        def view(value, kind, ident):
            if kind == "usage":
                U = T["usage_fit"]
                return U["text"], U["options"][data["usage_fit"]], U["impact"][data["usage_fit"]]
            if kind == "setup":
                src = setup_item(T, data, ident)[1]
                return src["text"].replace(" Pick every one that applies.", ""), src["answer"], src["impact"]
            src = T["fallback"] if kind == "fallback" else T["questions"][ident]
            return src["text"], src["options"][value], src["impact"]
        asked = lambda text, answer, ident: "%s <b>“%s”</b>%s" % (e(text), e(answer), note(ident))
        bears = lambda impact: e(", ".join(IM[i] for i in impact))
        vals = [it[0] for it in x["items"]]
        mine = sorted((by_id[it[3]] for it in x["items"] if it[3] in by_id), key=lambda r: r["n"])
        scores = [y["score"] for y in parts]
        ik = "intro_strongest" if x["score"] == max(scores) and scores.count(x["score"]) == 1 else "intro_weakest" if x["score"] == min(scores) and scores.count(x["score"]) == 1 else "intro"
        intro = [L[ik].replace("{company}", company).replace("{score}", str(x["score"])).replace("{part}", x["name"])]
        if key in L["part_covers"]:
            intro.append(L["part_covers"][key])
        join = lambda bits: bits[0] if len(bits) == 1 else "%s %s %s" % (", ".join(bits[:-1]), L["and"], bits[-1])
        clauses = []
        for v, ck in ((2, "count_top"), (1, "count_mid"), (0, "count_none")):
            c = vals.count(v)
            if not c:
                continue
            verb = L[ck][0 if c == 1 else 1]
            if len(vals) == 1:
                clauses.append(L["count_single"].replace("{verb}", verb))
            elif c == len(vals):
                clauses.append(L["count_all"].replace("{n}", NUM[c]).replace("{verb}", L[ck][1]))
            elif not clauses:
                clauses.append(L["count_first"].replace("{w}", cap(NUM[c])).replace("{n}", NUM[len(vals)]).replace("{verb}", verb))
            else:
                clauses.append("%s %s" % (NUM[c], verb))
        intro.append(join(clauses) + ".")
        if mine:
            split = join(["%s %s" % (NUM[sum(1 for r in mine if r["priority"] == k)], PR[k].lower()) for k in PRIORITIES if any(r["priority"] == k for r in mine)])
            kk = L["rec_one"] if len(mine) == 1 else L["rec_many"].replace("{k}", NUM[len(mine)])
            intro.append(L["intro_recs"].replace("{k}", kk).replace("{split}", split))
        else:
            intro.append(L["intro_no_recs"])
        p.append("<p>%s</p>" % e(" ".join(intro)))
        if key == "inventory" and data.get("skills_count") is not None:
            p.append('<p class="note">%s</p>' % e(L["skills_count"].replace("{n}", str(data["skills_count"]))))
        if mine:
            kinds = {it[3]: it for it in x["items"]}
            p.append("<table><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr>" % tuple(e(L[k]) for k in ("col_priority", "col_asked", "col_rec", "col_bears", "col_who")))
            for r in mine:
                value, _, kind, ident = kinds[r["id"]]
                text, answer, _ = view(value, kind, ident)
                p.append("<tr><td><span class=\"pr pr-%s\">%s</span> <span class=\"prn\">(%d)</span></td><td>%s</td><td>%s</td><td>%s</td><td>%s %s %s</td></tr>" % (
                    r["priority"], e(PR[r["priority"]]), r["n"], asked(text, answer, ident), e(r["text"]), bears(r["impact"]), e(r["who"]), e(L["settle_word"]), e(r["settle"][:1].lower() + r["settle"][1:])))
            p.append('</table><p class="note">%s</p>' % e(L["rec_number_note"]))
        if key == "operating":
            p.append("<h3>%s</h3><p class=\"note\">%s</p>%s" % (e(T["lifecycle"]["title"]), e(T["lifecycle"]["lead"]), lifecycle(T, ans)))
            p.append("<h3>%s</h3><p class=\"note\">%s</p>%s" % (e(co(C["title"])), e(co(C["lead"])), setup_map(T, data, company)))
            p.append('<div class="item"><div class="q">%s</div><div>%s</div>%s</div>' % (e("%s (%s)" % (C["where"]["label"], L["no_points"].lower())), e(C["where"]["lines"][data["claude_setup"]["where"]]), note("where")))
        if key == "operating":
            V, cs = C["levels"], data["claude_setup"]
            mname = ": " + str(cs["method_name"]).strip() if cs["method"] == 2 and str(cs.get("method_name") or "").strip() else ""
            today = [co(V["here"]) if cs["where"] in (0, 2) else V["not_here"], co(V["here"]) if cs["where"] in (1, 2) else V["not_here"],
                     co(V["method_lines"][cs["method"]]).replace("{name}", mname)]
            p.append('<h3>%s</h3><p class="note">%s</p><table class="levels"><tr><th></th>%s</tr>' % (e(V["title"]), e(V["lead"]), "".join("<th>%s</th>" % e(c) for c in V["cols"])))
            p.append("<tr><td><b>%s</b></td>%s</tr>" % (e(co(V["today_label"])), "".join("<td><b>%s</b></td>" % e(t) for t in today)))
            for row in V["rows"]:
                p.append("<tr><td><b>%s</b></td>%s</tr>" % (e(row[0]), "".join("<td>%s</td>" % e(c) for c in row[1:])))
            p.append("</table>")
            p.append('<p><a href="%s">%s</a></p>' % (e(V["link_url"]), e(V["link_label"])) if V["link_url"] else '<p style="color:#665B53;font-size:14px">%s</p>' % e(V["link_label"]))
        done = [it for it in x["items"] if it[0] == 2]
        p.append('<div class="keep"><h3>%s</h3>' % e(L["working_title"]))
        if done:
            p.append("<table class=\"wrapfirst\"><tr><th>%s</th><th>%s</th></tr>" % (e(L["col_asked"]), e(L["col_bears"])))
            for value, _, kind, ident in done:
                text, answer, impact = view(value, kind, ident)
                p.append("<tr><td>%s</td><td>%s</td></tr>" % (asked(text, answer, ident), bears(impact)))
            p.append("</table>")
        else:
            p.append("<p>%s</p>" % e(L["nothing_working"]))
        p.append("</div></section>")
        P.append("".join(p))

    # the setup
    st = {
        "truth": pair_band(ans["4c"] + ans["4d"]),
        "hub": pair_band(ans["4a"] + ans["4b"]),
        "agents": by_key["quality"]["band"],
        "operating": by_key["operating"]["band"],
        "inventory": by_key["inventory"]["band"],
        "impact": by_key["impact"]["band"],
    }
    S = T["setup"]
    P[0] = P[0].replace("@@SETUP@@", '<h3 class="newpage">%s</h3><p>%s</p>%s' % (e(co(S["title"])), e(co(S["lead"])), diagram(T, st, parts)))

    P.append(recs_section)

    # the customer truth layer
    R = T["truth_page"]
    p = ['<section class="page"><div class="eyebrow">%s · %s</div><h2>%s</h2><p>%s</p><h3>%s</h3>' % (e(S["truth_eyebrow"]), pill(st["truth"], S["status"][st["truth"]]), e(R["title"]), e(R["why"]), e(R["ways_title"]))]
    p.append('<div class="two"><div class="item"><div class="fix">%s</div>%s</div><div class="item"><div class="fix">%s</div>%s</div></div>' % (e(R["way_claude"]["name"]), e(R["way_claude"]["text"]), e(R["way_bubble"]["name"]), e(R["way_bubble"]["text"])))
    p.append("<h3>%s</h3><table class=\"wrapfirst\"><tr><th></th><th>%s</th><th>%s</th></tr>" % (e(R["reasons_title"]), e(R["way_claude"]["name"]), e(R["way_bubble"]["name"])))
    for r in R["reasons"]:
        p.append("<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (e(r["name"]), e(r["claude"]), e(r["bubble"])))
    p.append('</table><p>%s</p><p><a href="%s">%s: %s</a></p></section>' % (e(R["together"]), e(R["link"]), e(R["link_label"]), e(R["link"].replace("https://", ""))))
    P.append("".join(p))

    report = page("%s · %s" % (L["report_name"], company), "\n".join(P))

    # the CFO email, a file of its own
    fills = data.get("email_fills") or {}
    def bl(text):
        for k, blank in E["blanks"].items():
            text = text.replace("{blank:%s}" % k, str(fills.get(k) or "").strip() or blank)
        return text
    p = ['<section class="page"><div class="eyebrow">For your CFO</div><h2>%s</h2><p class="note">%s</p><div class="memo">' % (e(E["title"]), e(E["intro"]))]
    p.append("<p>%s<br>From: %s, %s, %s<br>Date: %s<br>%s</p>" % (e(bl(E["to"])), e(first), e(title), e(company), e(date), e(co(E["re"]))))
    p.append("<p>%s</p>" % e(E["opening"].replace("{total}", str(total)).replace("{verdict}", verdict["name"])))
    ok = []
    for part in T["parts"]:
        if part["key"] == "quality":
            if has_agent and by_key["quality"]["band"] == "green":
                ok.append(E["quality_agent"].replace("{met}", str(sum(1 for x in qual["points"] if x["met"]))))
            if not has_agent and qual["answer"] == 2:
                ok.append(E["quality_fallback_ok"])
            continue
        ok += [bl(E["in_place"][q]) for q in part["questions"] if ans[q] == 2]
        if part["key"] == "inventory" and data["usage_fit"] == 1:
            ok.append(E["usage_ok"])
        if part["key"] == "operating":
            ok += [E["in_place_setup"][k] for k in C["scored"] if setup_item(T, data, k)[0] == 2]
    ul = lambda xs: "<ul>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in xs)
    stand = []
    for x in parts:
        hkey = "quality_fallback" if x["key"] == "quality" and not has_agent else x["key"]
        stand.append(E["stand_line"].replace("{part}", x["name"]).replace("{score}", str(x["score"])).replace("{headline}", co(T["headlines"][hkey][x["band"]])))
    p.append("<p><b>%s</b></p>%s" % (e(E["stand_title"]), ul(stand)))
    if ok:
        p.append("<p><b>%s</b></p>%s" % (e(E["ok_title"]), ul(ok)))
    p.append("<p><b>%s</b></p>" % e(E["propose_title"]))
    if lead_recs:
        def do(r):
            if r["id"] == "quality":
                return E["do_quality"].replace("{met}", str(sum(1 for x in qual["points"] if x["met"])))
            if r["id"] == "fallback":
                return E["do_fallback"][qual["answer"]]
            if r["id"] == "usage_fit":
                return E["do_usage"][data["usage_fit"]]
            if r["id"] in E["do_setup"]:
                return E["do_setup"][r["id"]][setup_item(T, data, r["id"])[0]]
            return E["do"][r["id"]][ans[r["id"]]]
        p.append("<p>%s</p>" % e(E["propose_lead"][lead]))
        p.append("<ol>%s</ol>" % "".join("<li>%s <i>%s</i></li>" % (e(do(r)), e(", ".join(IM[i] for i in r["impact"]))) for r in lead_recs))
        if len(recs) > len(lead_recs):
            p.append("<p>%s</p>" % e(E["propose_more"].replace("{n}", str(len(recs) - len(lead_recs)))))
    else:
        p.append("<p>%s</p>" % e(T["no_recs"]))
    p.append("<p><b>%s</b></p><p>%s</p></div><div class=\"foot\">%s</div></section>" % (e(E["ask_title"]), e(bl(E["ask"])), e(L["footer"])))
    email = page("%s · %s" % (E["title"], company), "".join(p))

    # the grading of the agent, point by point, a file of its own
    grading = None
    if has_agent:
        name = str(qual.get("agent_name") or "").strip()
        met = sum(1 for x in qual["points"] if x["met"])
        X = T["quality_context"]
        pts = {str(x["point"]): x for x in qual["points"]}
        p = ['<section class="page"><div class="eyebrow">%s · %s</div><h2>%s</h2><p><b>%s</b></p><p>%s</p><p>%s</p><p class="note">%s</p>' % (e(L["report_name"]), e(company), e(G["title"].replace("{agent}", name) if name else G["title_noname"]), e(G["summary"].replace("{met}", str(met))), e(X["tested_long"]), e(X["meaning"]), e(T["quality_note"]))]
        for n in sorted(T["points"], key=int):
            pt, F = pts[n], T["points"][n]
            quote = str(pt.get("quote", "")).strip()
            reason = str(pt.get("reason") or "").strip()
            p.append('<div class="item"><div class="fix">%s. %s %s</div><table>' % (n, e(F["name"]), pill("green" if pt["met"] else "red", L["met"] if pt["met"] else L["not_met"])))
            p.append("<tr><th>%s</th><td>%s</td></tr>" % (e(G["asks"]), e(F["asks"])))
            p.append("<tr><th>%s</th><td>%s</td></tr>" % (e(G["found"]), "“%s”" % e(quote) if quote else e(T["no_quote"])))
            if reason:
                p.append("<tr><th>%s</th><td>%s</td></tr>" % (e(G["reading"]), e(reason)))
            if not pt["met"]:
                p.append("<tr><th>%s</th><td>%s</td></tr><tr><th>%s</th><td>%s</td></tr>" % (e(G["risk"]), e(F["risk"]), e(G["fix"]), e(F["fix"])))
            p.append("</table></div>")
        p.append('<p><a href="%s">%s</a></p><div class="foot">%s</div></section>' % ("ai-setup-report.html", e(G["back"]), e(L["footer"])))
        grading = page("%s · %s" % (G["title_noname"], company), "".join(p))
    return report, email, grading, next_step


def make_pdf(src, dst):
    """Print the report to PDF with a browser or a PDF library found on the machine. Returns True when the PDF exists."""
    names = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome", "msedge",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
    for name in names:
        exe = shutil.which(name) or (name if pathlib.Path(name).is_file() else None)
        if not exe:
            continue
        try:
            subprocess.run([exe, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", "--print-to-pdf=%s" % dst, src.resolve().as_uri()],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
        except (OSError, subprocess.SubprocessError):
            continue
        if dst.is_file() and dst.stat().st_size > 1000:
            return True
    try:
        import weasyprint  # only when the machine has it
        weasyprint.HTML(filename=str(src)).write_pdf(str(dst))
        return dst.is_file()
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("answers")
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    failures = []
    T = load(TEXT_FILE, failures)
    data = load(a.answers, failures)
    if T is not None and data is not None:
        check(data, T, pathlib.Path(a.answers).resolve().parent, failures)
    if failures:
        for f in failures:
            print("FAILS: " + f)
        sys.exit(1)
    parts, total, verdict, recs = score(data, T)
    report, email, grading, next_step = build(data, T, parts, total, verdict, recs)
    lines, lead, lead_recs = summary_lines(T, parts, recs)
    summary = {
        "total": total,
        "verdict": verdict["name"],
        "parts": [{"name": p["name"], "score": p["score"], "band": p["band"]} for p in parts],
        "executive_summary": lines,
        "start_with": {"title": T["exec"]["start"][lead], "recommendations": [r["text"] for r in lead_recs]} if lead_recs else None,
        "recommendations": len(recs),
        "next_step": next_step,
        "follow_up": T["follow_up"],
    }
    if not a.check:
        out = pathlib.Path(a.out) if a.out else pathlib.Path(a.answers).with_name("ai-setup-report.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
        summary["report"] = str(out)
        ef = out.with_name(T["email"]["file"])
        ef.write_text(email, encoding="utf-8")
        summary["cfo_email"] = str(ef)
        if grading:
            gf = out.with_name(T["grading"]["file"])
            gf.write_text(grading, encoding="utf-8")
            summary["agent_grading"] = str(gf)
        pdf = out.with_suffix(".pdf")
        summary["pdf"] = str(pdf) if make_pdf(out, pdf) else None
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

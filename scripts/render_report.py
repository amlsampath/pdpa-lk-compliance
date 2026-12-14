#!/usr/bin/env python3
"""Render a PDPA (Sri Lanka) audit as a single self-contained, visual HTML report.

Input : findings JSON written by the auditor (see references/findings-schema.md).
Output: HTML file (no network, no external assets). Open in a browser; use
        Print -> Save as PDF for a PDF copy (print styles included).

Usage: python3 render_report.py findings.json -o PDPA_REPORT.html
"""
import argparse, html, json, os, sys, datetime

# id: (title, act reference, what the Act requires (plain), what can go wrong if ignored)
C = {
"C01": ("Applicability", "s.2–3", "The Act covers processing in Sri Lanka, Sri Lankan organisations, and anyone offering services to, or monitoring, people in Sri Lanka.", "Assuming the Act does not apply, then discovering it does after a complaint."),
"C02": ("Lawful basis", "s.5, Sch. I", "Every use of personal data needs a recognised legal ground (consent, contract, legal duty, emergency, public interest, or legitimate interest).", "Data collected with no ground is unlawful processing; data subjects can demand erasure (s.16) and the Authority can order you to stop (s.35)."),
"C03": ("Valid, provable consent", "s.5(c), Sch. III", "Consent must be provable, separate from other terms, not forced for unneeded data, and withdrawable at any time.", "You cannot prove consent when challenged, so every consent-based use of data is exposed."),
"C04": ("Special categories", "s.5(b), Sch. II", "Health, biometrics, religion, ethnicity, politics, criminal records, sex life and children's data need stricter conditions.", "Highest-harm data handled like ordinary data: the worst place to have a breach or a complaint."),
"C05": ("Purpose limitation", "s.6", "Collect for specified, explicit, legitimate purposes and do not reuse them for incompatible ones.", "Reusing data for ads, AI training or sharing without a fresh basis becomes a violation."),
"C06": ("Data minimisation", "s.7", "Collect only what is adequate, relevant and proportionate.", "More data held means a bigger breach and a bigger liability."),
"C07": ("Accuracy", "s.8", "Keep data accurate and up to date; fix or erase errors without delay.", "Wrong data drives wrong decisions about real people."),
"C08": ("Retention limits", "s.9", "Keep identifiable data only as long as needed.", "Years of unneeded data sit exposed and must still be produced for access or erasure requests."),
"C09": ("Security", "s.10", "Use encryption, pseudonymisation, anonymisation and access controls against unauthorised access, loss and damage.", "A leak of readable personal data is a reportable breach (s.23) that invites inquiry, compensation orders and penalties."),
"C10": ("Privacy notice", "s.11, Sch. V", "Tell people, at collection, who you are, why, what, who gets it, where it goes, how long, and their rights.", "People never learn what happens to their data; the Authority can direct you to publish terms (s.32(c))."),
"C11": ("Accountability programme", "s.12", "Run a documented Data Protection Management Programme with records, oversight, complaints and breach detection.", "No records means no defence; the burden of proof on appeal is yours (s.38(10))."),
"C12": ("Right of access", "s.13", "Give people confirmation and a copy of their data on written request.", "Requests go unanswered and become complaints to the Authority."),
"C13": ("Withdraw / object", "s.14", "Stop processing when consent is withdrawn or a person objects to legitimate-interest processing.", "Unsubscribe or withdraw does nothing, so you keep processing unlawfully."),
"C14": ("Rectification", "s.15", "Correct or complete inaccurate data on request.", "Errors cannot be fixed, so complaints and appeals follow."),
"C15": ("Erasure", "s.16", "Erase data on request when processing is unlawful, consent is withdrawn, or the law requires.", "No real deletion path: soft-deleted data still counts as processed."),
"C16": ("Rights-request handling", "ss.17, 19", "Respond in writing without undue delay and within one month of receipt, including for s.18 review requests. A reasoned extension of up to two months requires notice before the first month expires. Record refusals and explain appeal rights. Requests are free unless DPA rules permit a fee.", "Missed deadlines and unrecorded refusals make it harder for people to exercise their rights."),
"C17": ("Automated decisions", "s.18", "People can ask for review of decisions made solely by automated processing with lasting impact.", "Automated rejections nobody can review."),
"C18": ("Data Protection Officer", "ss.20, 56", "Check the appointment triggers for Ministries, government departments and specified core activities. An external DPO may serve if they fulfil the statutory duties. Publish their contact details and send them to the Authority.", "No one is accountable for advising on compliance or working with the Authority."),
"C19": ("Processors & vendors", "s.21–22", "Use only processors with proper safeguards, under written contracts covering scope, duration, data types and instructions.", "Every analytics, email or cloud vendor holding personal data without a contract is an uncontrolled leak path."),
"C20": ("Breach readiness", "s.23", "Notify the Authority (and sometimes people) of breaches in the form and time set by rules.", "A breach is discovered and nobody knows who reports it, how, or when."),
"C21": ("Impact assessment (DPIA)", "ss.24–25", "Assess covered processing with DPO assistance and mitigate risks before processing. Submit the DPIA on written request and consult the Authority where s.25(7) applies.", "High-risk processing starts before the controller has identified safeguards."),
"C22": ("Cross-border transfers", "ss.26, 56", "Meet the applicable obligations and use DPA-specified instruments that bind recipients, or document a circumstance under s.26(3). Check the final directive’s application to the transfer and any restrictions on public authorities for prescribed data categories.", "Personal data moves abroad without a documented transfer route or required safeguards."),
"C23": ("Marketing messages", "s.27", "Send promotions only with consent, identify the sender, and include a free opt-out every time.", "Spam complaints plus unlawful use of contact data."),
"C24": ("Children (under 16)", "ss.5, 56, Sch. II", "Children's data is special-category; parent or guardian consent is required.", "Minors profiled or advertised to with their own 'consent', the most scrutinised failure."),
"C25": ("Identity-service licence", "s.34", "Providers of identity management and related services may need a licence from the Authority.", "Running an identity or verification service without the licence the law requires."),
"C26": ("Working with the Authority", "ss.17(3), 25, 32, 35", "Be able to produce records, DPIAs and refusal reasons, and to obey the Authority's written directives on time.", "A directive arrives and nobody can find the records or act on it in time, which is how penalties start (s.38)."),
}
STATUS = {"fail": "Not met", "partial": "Partly met", "pass": "Met", "na": "Not applicable"}
SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}
SEV_TEXT = {"critical": "Fix now", "high": "Fix soon", "medium": "Plan it", "low": "Tidy up"}
# The life of personal data, in the order a developer thinks about it.
STAGES = [
 ("1", "Collecting data", "Are you allowed to take it, and did people agree?", ["C02", "C03", "C04", "C24", "C05", "C06", "C10", "C23"]),
 ("2", "Keeping it safe", "Is it protected, correct and not kept too long?", ["C09", "C07", "C08"]),
 ("3", "Sharing it", "Who else gets it, and does it leave the country?", ["C19", "C22"]),
 ("4", "People's rights", "Can people see, fix or delete their data?", ["C12", "C13", "C14", "C15", "C16", "C17"]),
 ("5", "Running it properly", "Is someone responsible, and is there a plan?", ["C01", "C11", "C18", "C20", "C21", "C25", "C26"]),
]
PLAIN = {
"C01":"Does the law apply to you","C02":"A good reason to collect data","C03":"Asking permission properly","C04":"Sensitive data (health, ID photos)",
"C05":"Using data only as promised","C06":"Collecting only what you need","C07":"Keeping data correct","C08":"Not keeping data forever",
"C09":"Protecting data from leaks","C10":"Telling people what you do","C11":"Records and a compliance plan","C12":"Letting people see their data",
"C13":"Letting people say stop","C14":"Letting people correct it","C15":"Letting people delete it","C16":"Answering rights requests on time",
"C17":"Human review of automated decisions","C18":"A named data protection officer","C19":"Contracts with vendors","C20":"Being ready for a data leak",
"C21":"Checking risks before big projects","C22":"Sending data abroad safely","C23":"Marketing only with permission","C24":"Children's data (under 16)",
"C25":"Licence for identity services","C26":"Ready to work with the Authority"}
def E(x):
    return html.escape("" if x is None else str(x))

def norm_status(s):
    s = (s or "").lower().strip()
    return {"❌": "fail", "not aligned": "fail", "fail": "fail", "⚠️": "partial", "partial": "partial",
            "✅": "pass", "aligned": "pass", "pass": "pass", "n/a": "na", "na": "na", "➖": "na"}.get(s, "partial")

def dot(st):
    return f'<span class="dot {st}" title="{STATUS[st]}"></span>'

def build(d):
    given = {it["id"]: it for it in d.get("criteria", [])}
    rows = {}
    for cid, (title, ref, req, risk) in C.items():
        it = dict(given.get(cid, {"finding": "Not assessed in this audit."}))
        it["status"] = norm_status(it.get("status")) if cid in given else "partial"
        it.update(cid=cid, title=title, ref=ref, req=req, risk=risk, sev=(it.get("severity") or "").lower())
        rows[cid] = it
    n = {k: sum(1 for r in rows.values() if r["status"] == k) for k in STATUS}
    applicable = len(rows) - n["na"]
    score = (n["pass"] + 0.5 * n["partial"]) / applicable if applicable else 1
    pct = round(100 * score)
    critical = any(r["status"] == "fail" and r["sev"] == "critical" for r in rows.values())
    if n["fail"] == 0 and n["partial"] == 0:
        cls, head, sub = "pass", "Looking good", "The project met every applicable criterion in this assessment."
    elif critical or score < 0.5:
        cls, head, sub = "fail", "Not there yet", "This project has significant gaps against the amended requirements."
    else:
        cls, head, sub = "partial", "Partly there", "Most of the basics are in place, but some gaps remain."
    issues = sorted([r for r in rows.values() if r["status"] in ("fail", "partial")],
                    key=lambda r: (r["status"] != "fail", SEV_ORDER.get(r["sev"], 4), r["cid"]))
    proj = E(d.get("project", "Project"))
    date = E(d.get("date", datetime.date.today().isoformat()))
    summary = E(d.get("summary") or "")

    p = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         f'<title>Data protection report: {proj}</title><style>{CSS}</style></head><body><div class="page">']

    # 1. Top: one number, one sentence
    p.append(f"""<header class="top">
<p class="kicker">Sri Lanka Personal Data Protection Act · report for</p>
<h1>{proj}</h1>
<div class="hero {cls}"><div class="pct">{pct}<small>%</small></div>
<div class="hs"><h2>{head}</h2><p>{sub}</p>{('<p class="sum">'+summary+'</p>') if summary else ''}</div></div>
<ul class="chips"><li class="fail"><b>{n['fail']}</b> need fixing</li><li class="partial"><b>{n['partial']}</b> partly done</li><li class="pass"><b>{n['pass']}</b> fine</li>{('<li class="na"><b>'+str(n['na'])+'</b> not relevant</li>') if n['na'] else ''}</ul>
<p class="foot">Gazette 2498/16 appoints 1 January 2027 for sections 2 and 3 and Parts I and III. The DPA’s November 2026 implementation update lists Parts II (rights), IV (marketing) and VII (penalties) as awaiting commencement. Verify applicable Orders as of the audit date. Gaps under pending provisions indicate readiness work.</p>
<p class="foot">{date} · {E(d.get('scope','whole project'))}. The readiness percentage counts "partly done" as half.</p></header>""")

    # 2. Start here
    if issues:
        top = [r for r in issues if r["status"] == "fail"][:3] or issues[:3]
        p.append('<section class="start"><h2>Start here</h2><p class="intro">If you only do three things, do these.</p><ol>')
        for r in top:
            f = r.get("fix") or []
            f = [f] if isinstance(f, str) else f
            p.append(f'<li><a href="#{r["cid"]}"><b>{E(PLAIN[r["cid"]])}</b><span>{E(f[0]) if f else E(r.get("finding",""))}</span></a></li>')
        p.append('</ol></section>')

    # 3. Everything, grouped by stage, expandable
    p.append('<section class="all"><h2>All the problems</h2><p class="intro">Grouped by what happens to personal data. Tap a problem to see what is wrong and how to fix it.</p>')
    for num, name, q, ids in STAGES:
        live = [c for c in ids if rows[c]["status"] != "na"]
        sp = (sum(1 for c in live if rows[c]["status"] == "pass") + 0.5 * sum(1 for c in live if rows[c]["status"] == "partial")) / len(live) if live else None
        spct = f"{round(100*sp)}% fine" if sp is not None else "not relevant"
        bad = [c for c in ids if rows[c]["status"] in ("fail", "partial")]
        okc = len([c for c in live if rows[c]["status"] == "pass"])
        bad.sort(key=lambda c: (rows[c]["status"] != "fail", SEV_ORDER.get(rows[c]["sev"], 4), c))
        p.append(f'<div class="group"><div class="gh"><h3><span>{num}</span>{name}</h3><span class="gp">{spct}</span></div><p class="gq">{q}</p>')
        for c in bad:
            r = rows[c]
            ev = r.get("evidence") or []
            ev_html = "".join(f"<code>{E(str(x))}</code>" for x in ev)
            fixes = r.get("fix") or []
            fixes = [fixes] if isinstance(fixes, str) else fixes
            fix_html = "".join(f"<li>{E(f)}</li>" for f in fixes) or "<li>Follow the matching pattern in the skill's remediation guide.</li>"
            tag = SEV_TEXT.get(r["sev"], STATUS[r["status"]])
            p.append(f"""<details class="item {r['status']}" id="{c}"><summary>{dot(r['status'])}<span class="it">{E(PLAIN[c])}</span><span class="tag">{E(tag)}</span></summary>
<div class="inside"><div class="two"><div><h4>What is wrong</h4><p>{E(r.get('finding',''))}</p>{('<div class="ev"><span>Where in your code</span>'+ev_html+'</div>') if ev_html else ''}</div>
<div><h4>How to fix it</h4><ol>{fix_html}</ol>{('<p class="eff">Effort: '+E(r['effort'])+'</p>') if r.get('effort') else ''}</div></div>
<p class="why"><b>Why it matters.</b> {E(r['risk'])}</p>
<p class="law"><b>What the law says</b> ({E(r['ref'])}). {E(r['req'])}</p></div></details>""")
        if not bad:
            p.append('<p class="clear">Nothing to fix here.</p>')
        elif okc:
            p.append(f'<p class="clear">{okc} other {"check is" if okc == 1 else "checks are"} fine.</p>')
        p.append('</div>')
    p.append('</section>')

    # 4. More, tucked away
    more = []
    more.append("""<details><summary>What can happen if nothing changes</summary><div class="inside"><ul class="plain">
<li><b>The Authority can investigate you</b> and order you to stop or fix things (ss.32, 35).</li>
<li><b>You can be made to pay</b> people who were harmed (s.35).</li>
<li><b>Fines:</b> ignoring its order costs up to Rs. 10 million each time, doubled for repeats (s.38).</li>
<li><b>Managers can be held responsible</b> unless they show they did not know or took care (s.38(6)).</li>
<li><b>You must prove you complied</b> if you appeal (s.38(10)), so keep records.</li></ul>
<p class="note">Fines apply to ignoring an order, not to a first mistake. Fixing early is the cheap path.</p></div></details>""")
    inv = d.get("inventory") or []
    if inv:
        t = ['<details><summary>Personal data we found</summary><div class="inside"><div class="tw"><table><thead><tr><th>Data</th><th>Where</th><th>Used for</th><th>Goes to</th></tr></thead><tbody>']
        for x in inv:
            t.append(f'<tr{" class=sp" if x.get("special") else ""}><td>{E(str(x.get("data","")))}{" (sensitive)" if x.get("special") else ""}</td><td><code>{E(str(x.get("where","")))}</code></td><td>{E(str(x.get("purpose","")))}</td><td>{E(str(x.get("third_parties","")))}</td></tr>')
        t.append('</tbody></table></div></div></details>')
        more.append("".join(t))
    org = d.get("organisational") or []
    if org:
        more.append('<details><summary>Things that need a person, not code</summary><div class="inside"><ul class="plain">' + "".join(f"<li>{E(x)}</li>" for x in org) + '</ul></div></details>')
    cov = d.get("coverage") or {}
    if cov:
        more.append(f'<details><summary>How much we checked</summary><div class="inside"><p><b>{E(str(cov.get("files_scanned","?")))}</b> files read and <b>{E(str(cov.get("flows_traced","?")))}</b> data flows followed. {E(cov.get("notes",""))}</p>'
                    + (f'<p class="note">Not covered: {E(cov["not_covered"])}</p>' if cov.get("not_covered") else '') + '</div></details>')
    ver = d.get("verify") or ["Start dates of each part of the Act (s.1)", "Breach reporting rules (s.23)", "Final transfer directive and prescribed public-authority data categories (s.26)", "When a data protection officer or impact assessment is required (ss.20, 24)", "Exceptions to free rights requests (s.17(6))"]
    more.append('<details><summary>Please double-check these with the Authority</summary><div class="inside"><p>The Act leaves these details to rules published later:</p><ul class="plain">' + "".join(f"<li>{E(x)}</li>" for x in ver) + '</ul></div></details>')
    p.append('<section class="more"><h2>More information</h2>' + "".join(more) + '</section>')
    p.append('<footer>An engineering check, not legal advice. Based on Act No. 9 of 2022 as amended by Act No. 22 of 2025. Print this page and choose Save as PDF for a PDF copy.</footer></div>'
             '<script>(function(){function o(){var h=location.hash.slice(1);if(!h)return;var e=document.getElementById(h);if(e&&e.tagName==="DETAILS"){e.open=true;e.scrollIntoView();}}'
             'addEventListener("hashchange",o);o();addEventListener("beforeprint",function(){document.querySelectorAll("details").forEach(function(x){x.open=true;});});})();</script></body></html>')
    return "".join(p)

CSS = """
:root{--paper:#f6f2ea;--card:#fffdf8;--ink:#201b15;--ink2:#5a5247;--ink3:#857d70;--line:rgba(32,27,21,.14);
--fail:#b3261e;--partial:#b7791f;--pass:#2f6b4f;--na:#9a9388;--maroon:#8d153a;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Charter,Georgia,serif;
--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.6 var(--sans);-webkit-text-size-adjust:100%}
.page{max-width:760px;margin:0 auto;padding:48px 20px 64px}
h1,h2,h3{font-family:var(--serif);font-weight:500;margin:0}h2{font-size:28px;line-height:1.2}h4{font:600 13px var(--sans);color:var(--ink2);margin:0 0 6px}
p{margin:0 0 12px}.intro{color:var(--ink2);margin:6px 0 20px}a{color:inherit}code{font:13px/1.5 var(--mono)}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%;flex:none}
.dot.fail{background:var(--fail)}.dot.partial{background:linear-gradient(90deg,var(--partial) 50%,transparent 50%);box-shadow:inset 0 0 0 2px var(--partial)}
.dot.pass{box-shadow:inset 0 0 0 2px var(--pass)}.dot.na{box-shadow:inset 0 0 0 2px var(--na)}
/* top */
.kicker{font:500 14px var(--sans);color:var(--maroon);margin:0 0 6px}h1{font-size:clamp(30px,6vw,44px);line-height:1.1;margin-bottom:28px}
.hero{display:flex;gap:28px;align-items:center;padding:28px 0;border-top:2px solid var(--ink);border-bottom:1px solid var(--line)}
.hero.fail{--c:var(--fail)}.hero.partial{--c:var(--partial)}.hero.pass{--c:var(--pass)}
.pct{font:500 clamp(80px,22vw,120px)/.85 var(--serif);color:var(--c)}.pct small{font-size:.4em;margin-left:2px}
.hs h2{color:var(--c);margin-bottom:6px}.hs p{margin:0;color:var(--ink2);font-size:18px;line-height:1.5}.hs .sum{margin-top:8px;font-size:15px;color:var(--ink3)}
.chips{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 12px;padding:0}
.chips li{padding:6px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);font-size:15px}.chips b{font-family:var(--serif);font-size:20px;font-weight:500;margin-right:2px}
.chips .fail b{color:var(--fail)}.chips .partial b{color:var(--partial)}.chips .pass b{color:var(--pass)}
.foot{font-size:13px;color:var(--ink3);margin:0}
/* start here */
.start{margin-top:48px}.start ol{list-style:none;counter-reset:n;margin:0;padding:0}
.start li{counter-increment:n;margin-bottom:10px}.start li a{display:grid;grid-template-columns:44px 1fr;align-items:baseline;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px 16px 8px}
.start li a::before{content:counter(n);font:500 30px/1 var(--serif);color:var(--maroon);text-align:center;grid-row:span 2}
.start li b{font:500 19px/1.3 var(--serif)}.start li span{color:var(--ink2);font-size:15px;margin-top:2px}.start li a:hover{border-color:var(--ink3)}
/* groups */
.all{margin-top:56px}.group{margin-bottom:32px}
.gh{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:2px solid var(--ink);padding-bottom:6px}
.gh h3{font-size:22px;display:flex;gap:10px;align-items:baseline}.gh h3 span{font:500 15px var(--mono);color:var(--maroon)}.gp{font-size:14px;color:var(--ink2)}
.gq{font-size:15px;color:var(--ink2);margin:8px 0 12px}
.item{background:var(--card);border:1px solid var(--line);border-radius:10px;margin-bottom:8px;scroll-margin-top:16px}
summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:12px;padding:14px 16px}summary::-webkit-details-marker{display:none}
summary::after{content:"+";margin-left:auto;font:400 22px/1 var(--sans);color:var(--ink3);padding-left:8px}details[open]>summary::after{content:"–"}
.it{font:500 17px/1.35 var(--sans);flex:1}.tag{font-size:13px;font-weight:600;white-space:nowrap}.item.fail .tag{color:var(--fail)}.item.partial .tag{color:var(--partial)}
.item[open]{border-color:var(--ink3)}summary:focus-visible{outline:2px solid var(--maroon);outline-offset:2px;border-radius:10px}
.inside{padding:4px 18px 18px 40px}.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}.inside p{font-size:15.5px}
.inside ol{margin:0;padding-left:20px;font-size:15.5px}.inside li{margin-bottom:6px}.eff{font-size:13px;color:var(--ink3);margin:8px 0 0}
.ev{margin-top:8px}.ev span{display:block;font-size:12.5px;color:var(--ink3);margin-bottom:2px}.ev code{display:block;background:rgba(32,27,21,.06);border-radius:4px;padding:2px 8px;margin:3px 0;word-break:break-all}
.why{margin-top:16px;padding-top:14px;border-top:1px solid var(--line)}.law{font-size:14px!important;color:var(--ink2)}
.clear{font-size:14px;color:var(--pass);margin:8px 0 0}.group .clear:not(:only-of-type){color:var(--ink3)}
/* more */
.more{margin-top:48px}.more h2{margin-bottom:14px}.more>details{border-top:1px solid var(--line);border-radius:0;background:none;margin:0}.more>details:last-of-type{border-bottom:1px solid var(--line)}
.more summary{padding:16px 4px;font:500 18px var(--serif)}.more .inside{padding:0 4px 18px}
.plain{margin:0;padding-left:20px}.plain li{margin-bottom:8px}.note{font-size:14px;color:var(--ink2)}
.tw{overflow:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:8px 10px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}th{font:600 13px var(--sans);color:var(--ink2)}tr.sp td:first-child{box-shadow:inset 3px 0 0 var(--fail)}
footer{margin-top:48px;font-size:13px;color:var(--ink3)}
@media(max-width:640px){body{font-size:16px}.hero{flex-direction:column;align-items:flex-start;gap:12px}.two{grid-template-columns:1fr}.inside{padding-left:18px}}
@media print{body{background:#fff}.page{max-width:none;padding:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}.item,.start li{break-inside:avoid}summary::after{display:none}}
"""

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("findings"); ap.add_argument("-o", "--out", default="PDPA_REPORT.html")
    ap.add_argument("--force", action="store_true", help="overwrite the output file if it exists")
    a = ap.parse_args()
    if os.path.exists(a.out) and not a.force:
        sys.exit(f"{a.out} already exists; ask the user, then re-run with --force to overwrite")
    try:
        d = json.load(open(a.findings, encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"cannot read findings: {e}")
    open(a.out, "w", encoding="utf-8").write(build(d))
    print(f"wrote {a.out}")

if __name__ == "__main__":
    main()

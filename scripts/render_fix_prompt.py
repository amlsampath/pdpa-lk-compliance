#!/usr/bin/env python3
"""Turn findings.json (same file used by render_report.py) into a detailed, reviewable
FIX_PROMPT.md that the user can read, edit (untick tasks, answer decisions) and then hand
back to Claude to implement. Read-only on the project; writes only the output file.

Usage: python3 render_fix_prompt.py findings.json -o FIX_PROMPT.md
"""
import argparse, json, sys, datetime

SEV = {"critical": 0, "high": 1, "medium": 2, "low": 3}
SEV_LABEL = {"critical": "Critical", "high": "High", "medium": "Medium", "low": "Low"}
PLAIN = {
"C01":"Does the law apply","C02":"Lawful basis for collecting data","C03":"Valid, provable consent","C04":"Sensitive (special-category) data",
"C05":"Purpose limitation","C06":"Data minimisation","C07":"Accuracy","C08":"Retention limits","C09":"Security of personal data",
"C10":"Privacy notice","C11":"Accountability records and programme","C12":"Right of access","C13":"Withdraw consent / object","C14":"Rectification",
"C15":"Erasure","C16":"Rights-request handling (21 working days)","C17":"Automated decisions","C18":"Data Protection Officer","C19":"Processors and vendors",
"C20":"Breach readiness","C21":"Impact assessment (DPIA)","C22":"Cross-border transfers","C23":"Marketing messages","C24":"Children's data (under 16)",
"C25":"Identity-management licence","C26":"Working with the Authority"}
REF = {"C01":"s.2–3","C02":"s.5, Sch. I","C03":"s.5(c), Sch. III","C04":"s.5(b), Sch. II","C05":"s.6","C06":"s.7","C07":"s.8","C08":"s.9","C09":"s.10",
"C10":"s.11, Sch. V","C11":"s.12","C12":"s.13","C13":"s.14","C14":"s.15","C15":"s.16","C16":"ss.17, 19","C17":"s.18","C18":"s.20","C19":"ss.21–22",
"C20":"s.23","C21":"ss.24–25","C22":"s.26","C23":"s.27","C24":"ss.5, 56, Sch. II","C25":"s.34","C26":"ss.17(3), 25, 32, 35"}
# how to prove the fix worked
ACCEPT = {
"C02":["Every personal-data field/flow is mapped to a Schedule I condition in a data inventory file","No field is collected without a documented condition"],
"C03":["Each consent purpose has its own unticked control","A consent record (who, when, purpose, policy version) is stored for every grant and withdrawal","Withdrawal is as easy as giving consent and is told to the user before they consent"],
"C04":["Special-category data has a Schedule II condition (explicit consent or other) recorded","It is encrypted at rest and readable only by roles that need it","Any public exposure is removed and verified"],
"C05":["Each purpose is documented and no data is reused for an incompatible purpose"],
"C06":["Fields not needed for a stated purpose are removed or made optional","API responses return only needed fields"],
"C07":["Users can correct their data and the correction reaches all copies"],
"C08":["A retention period exists for each data category and a scheduled job enforces it","Hard delete or anonymisation actually runs (test it)"],
"C09":["Passwords use argon2id/bcrypt; no hardcoded secrets remain (rotate any that were committed)","Personal data is not written to logs, URLs or error trackers","TLS is enforced; storage is private; access follows least privilege"],
"C10":["A privacy notice covers every Schedule V item and is linked at every collection point","The notice matches what the code actually does"],
"C11":["Data inventory, procedures and an owner exist in the repo docs"],
"C12":["A user (or documented admin procedure) can export all of their personal data in a readable format"],
"C13":["Withdrawing consent or objecting stops the processing, including in mail lists, analytics and vendors"],
"C14":["A user can correct inaccurate data; change propagates to copies"],
"C15":["Deletion removes or irreversibly anonymises data in DB, files, caches, search, analytics and vendors (test with a dummy user)","Backup expiry is documented"],
"C16":["Requests are logged with a due date of 21 working days, a decision, reasons for any refusal, and appeal information"],
"C17":["Automated decisions with significant effect have a request-human-review path and are disclosed in the privacy notice"],
"C18":["DPO decision recorded; if required, contact details are published and sent to the Authority"],
"C19":["Every vendor receiving personal data is listed with a written contract and the minimum data sent"],
"C20":["A breach runbook names an owner, the steps and the notification route; logs are enough to scope a breach"],
"C21":["A DPIA exists before the high-risk processing runs and is updated when the technology or process changes"],
"C22":["Each foreign destination has a recorded s.26 basis (adequacy decision, specified safeguard instrument, or explicit informed consent) and is disclosed in the notice"],
"C23":["Marketing goes only to people who opted in, every message identifies the sender and has a free opt-out, and a suppression list is honoured"],
"C24":["Under-16 users are blocked or handled with parent/guardian consent; no profiling or ads for children"],
"C25":["The licence requirement is confirmed with the Authority and, if applicable, the licence is held and referenced in the project docs"],
"C26":["A named contact and procedure exist for Authority requests","Refusal records, processing records and DPIAs can be produced on request"],
}

def lst(x):
    return [x] if isinstance(x, str) else (x or [])

def build(d):
    proj = d.get("project", "this project")
    crit = [c for c in d.get("criteria", []) if str(c.get("status", "")).lower() in ("fail", "partial", "❌", "⚠️", "not aligned")]
    crit.sort(key=lambda c: (0 if str(c.get("status", "")).lower() in ("fail", "❌", "not aligned") else 1, SEV.get((c.get("severity") or "").lower(), 4), c.get("id", "")))
    o = []
    o.append(f"# Fix plan for {proj}: PDPA (Sri Lanka) alignment\n")
    o.append(f"_Generated {datetime.date.today().isoformat()} from the audit findings. **Review and edit this file, then tell Claude to run it.** Untick (`[ ]`) any task you do not want, and answer the questions near the end._\n")
    o.append("## 1. Goal\n")
    o.append(f"Bring **{proj}** into alignment with Sri Lanka's Personal Data Protection Act, No. 9 of 2022 by fixing the {len(crit)} gaps below, without changing what the product does for its users.\n")
    o.append("## 2. Rules for whoever executes this\n")
    for r in [
        "Work only on the tasks ticked `[x]` below. Do not add features or refactor unrelated code.",
        "One task at a time, in the order listed. Keep each change small and reviewable (one commit or one clearly separated diff per task).",
        "Before editing, read the files named in each task and confirm the problem still exists. If it does not, say so and skip it.",
        "Never copy real personal data, secrets or `.env` values into code, commits, logs or reports. Use fake data in tests.",
        "Do not weaken security, remove tests, or disable checks to make something pass.",
        "If a task needs a decision only the organisation can make (retention periods, vendor contracts, DPO), stop and ask instead of guessing.",
        "After each task: run the project's tests/linters, show a short summary of what changed (files and why), and check the task's acceptance criteria.",
        "At the end: re-run the audit scanner, update the findings file, and regenerate the HTML report so the percentage reflects the fixes.",
        "Section numbers refer to the Act as certified on 19 March 2022. Where the Act leaves detail to rules (breach timing, DPO/DPIA thresholds, adequate countries, fees), do not invent numbers; leave a clearly marked TODO and ask.",
    ]:
        o.append(f"- {r}")
    o.append("\n## 3. Tasks\n")
    if not crit:
        o.append("No failing or partial criteria were recorded. Nothing to fix.\n")
    for i, c in enumerate(crit, 1):
        cid = c.get("id", "C??")
        st = "Not met" if str(c.get("status", "")).lower() in ("fail", "❌", "not aligned") else "Partly met"
        sev = SEV_LABEL.get((c.get("severity") or "").lower(), st)
        o.append(f"### Task {i}: {PLAIN.get(cid, cid)} ({cid}, {REF.get(cid, '')})")
        o.append(f"- [x] **Include this task** · Severity: **{sev}** · Status: {st}" + (f" · Effort: {c['effort']}" if c.get("effort") else ""))
        o.append(f"\n**What is wrong:** {c.get('finding', '')}\n")
        ev = lst(c.get("evidence"))
        if ev:
            o.append("**Where:**")
            o += [f"- `{e}`" for e in ev]
            o.append("")
        o.append("**Change required:**")
        steps = lst(c.get("fix")) or ["Apply the matching pattern in references/remediation-patterns.md"]
        o += [f"{n}. {s}" for n, s in enumerate(steps, 1)]
        o.append("\n**Done when (acceptance criteria):**")
        o += [f"- [ ] {a}" for a in ACCEPT.get(cid, [f"Re-checking {cid} against the Act gives 'met'"])]
        o.append("")
    org = d.get("organisational") or []
    if org:
        o.append("## 4. Not code: needs a person or the organisation\n")
        o.append("Claude will not attempt these; it can draft documents if you ask.\n")
        o += [f"- [ ] {x}" for x in org]
        o.append("")
    o.append("## 5. Questions for you before starting\n")
    o.append("Write your answer after each question. Leave blank to let Claude choose a sensible default and tell you what it chose.\n")
    qs = ["Which environments may be changed (local only, or also staging/production configs)?",
          "Are database migrations allowed, and may data be deleted or anonymised for erasure and retention tasks?",
          "Retention period per data category (for example accounts, logs, backups):",
          "Should changes be committed to a new branch for review, or left uncommitted in the working tree?",
          "Anything in the task list that must NOT be touched?"]
    ids = {c.get("id") for c in crit}
    if "C22" in ids or "C19" in ids: qs.insert(2, "Which vendors/regions are fixed and which can be replaced?")
    if "C03" in ids or "C10" in ids: qs.insert(2, "Languages needed for the consent screens and privacy notice (English, Sinhala, Tamil)?")
    o += [f"{n}. {q}\n   Answer: " for n, q in enumerate(qs, 1)]
    o.append("\n## 6. Start\n")
    o.append("When you have reviewed this file, tell Claude: **\"Run FIX_PROMPT.md\"**. Claude will confirm the ticked tasks, then implement them one by one using the rules above.")
    return "\n".join(o) + "\n"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("findings"); ap.add_argument("-o", "--out", default="FIX_PROMPT.md")
    a = ap.parse_args()
    try:
        d = json.load(open(a.findings, encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"cannot read findings: {e}")
    open(a.out, "w", encoding="utf-8").write(build(d))
    print(f"wrote {a.out}")

if __name__ == "__main__":
    main()

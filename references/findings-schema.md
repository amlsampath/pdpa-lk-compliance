# findings.json schema (input to scripts/render_report.py)

Write this file during the audit, then run:
`python3 <skill-dir>/scripts/render_report.py findings.json -o PDPA_REPORT.html`

```json
{
  "project": "Acme Shop",
  "date": "2026-12-03",
  "role": "controller",
  "scope": "entire repository (api/, web/, mobile/, infra/)",
  "summary": "One or two honest sentences on the overall position.",
  "criteria": [
    {
      "id": "C09",
      "status": "fail",            // fail | partial | pass | na
      "severity": "critical",      // critical | high | medium | low (for fail/partial)
      "finding": "Passwords are hashed with unsalted MD5 and NIC numbers are stored in plaintext.",
      "evidence": ["api/auth.js:41", "db/schema.sql:17"],
      "fix": ["Switch to argon2id and rehash on next login", "Encrypt nic at field level with a KMS key"],
      "effort": "M"
    }
  ],
  "inventory": [
    {"data": "NIC number", "where": "db/schema.sql:17", "category": "identity", "special": false, "purpose": "KYC", "third_parties": "none"}
  ],
  "coverage": {"files_scanned": 412, "flows_traced": 9, "notes": "All source and config read.", "not_covered": "Production infra, vendor contracts."},
  "organisational": ["Appoint and publish a DPO (C18)", "Sign written contracts with analytics vendors (C19)"],
  "verify": ["Breach-notification rules (s.23)"]
}
```

Rules
- Include all 26 ids (C01–C26). Any id left out is shown as "Not assessed" (partial); do not leave ids out silently.
- `finding` must state what is wrong in the user's project in plain words. `evidence` holds `path:line` only, never real personal data or secrets.
- Be honest: use `pass` only with evidence, `na` only with a reason in `finding`.
- The renderer computes readiness against the amended Act. A critical failure or score below 50% indicates significant gaps. Record applicable commencement Orders in `verify` and describe gaps under pending provisions as readiness gaps.

The same file also feeds `scripts/render_fix_prompt.py` (writes `FIX_PROMPT.md`). For a useful fix prompt, give every `fail`/`partial` item concrete `fix` steps, `evidence` paths and an `effort`.

Optional per-criterion fields used by the fix prompt: `"risk_level": "Low|Medium|High"` (overrides the default) and `"regression": ["login still works", "checkout total unchanged"]` (things that must keep working after this fix).

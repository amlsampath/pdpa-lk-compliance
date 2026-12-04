# Report Template

Write `PDPA_COMPLIANCE_REPORT.md` using this structure.

```markdown
# PDPA (Sri Lanka) Compliance Report – <project name>

Date: <YYYY-MM-DD> · Scope: <paths/modules audited> · Role assumed: <controller|processor>
> Engineering assessment, not legal advice. Based on the Act as certified 19 March 2022; confirm current Data Protection Authority rules and ministerial regulations.

## 1. Verdict
**Overall: NOT ALIGNED | PARTIALLY ALIGNED | ALIGNED** with the Personal Data Protection Act, No. 9 of 2022.
❌ n · ⚠️ n · ✅ n · ➖ n

## 2. Applicability
<why the Act applies / assumptions made>

## 3. Personal data inventory (discovered)
| Data / field | Location | Category | Special? | Purpose (inferred) | Retention | Third parties |

## 4. Criteria results
| ID | Criterion | Status | Severity | Evidence |
|----|-----------|--------|----------|----------|
| C02 | Lawful processing (s.5, Sch I) | ❌ | High | `src/signup.ts:41` collects phone with no basis recorded |

## 5. Required changes (prioritised)
### Critical
1. **<title>** (C09) – Problem: … Evidence: `file:line`. Change: … Effort: S/M/L.
### High / Medium / Low
…

## 6. Organisational actions (cannot be fixed in code)
- Appoint and publish a DPO and tell the Authority (C18) · Written contracts with processors (C19) · Breach procedure and notification route (C20) · DPIA where required (C21) · Publish privacy notice (C10) · Document the Data Protection Management Programme (C11).

## 7. Items to verify
- Current commencement/phase-in dates (s.1), breach-notification rules (s.23), adequate-country list (s.26), DPO/DPIA scale thresholds (ss.20, 24), prescribed fees (s.17(6)).

## 8. Suggested next steps
Ordered, with the offer to implement approved fixes.
```

Keep evidence precise (`path:line`). Do not paste real personal data or secrets into the report.

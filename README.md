# pdpa-lk-compliance

A [Claude Code](https://claude.com/claude-code) skill that audits any software project against Sri Lanka's **Personal Data Protection Act, No. 9 of 2022, as amended by Act No. 22 of 2025** and tells you:

1. which criteria your project **does not meet**, with `file:line` evidence, and
2. the **specific changes** needed to align it.

Works on any language or framework: it reads schemas, code, config, SDKs and docs, and runs a language-agnostic heuristic scanner for a fast personal-data inventory.

> **Not legal advice.** This audit measures readiness against the amended Act. Gazette No. 2498/16 appoints 1 January 2027 for sections 2 and 3 and Parts I and III. Part II rights await a separate commencement Order. See the [official sources](references/criteria.md) for commencement and delegated requirements.

## What it checks (26 criteria, mapped to the Act)

| Area | Criteria | Act |
|------|----------|-----|
| Scope | Applicability | s.2–3 |
| Processing principles | Lawful basis, consent conditions, special categories, purpose, minimisation, accuracy, retention, security, transparency (privacy notice), accountability programme | ss.4–12, Schedules I–III, V |
| Data-subject rights | Access, withdrawal/objection, rectification, erasure, one-month request handling & appeals, automated decisions | ss.13–19 |
| Governance | DPO, processors/joint controllers, breach notification, DPIA, cross-border transfers | ss.20–26 |
| Regulator | Identity-service licence; working with the Authority (records, directives, inquiries) | ss.17(3), 25, 32–35, 38 |
| Marketing | Solicited messages (opt-in, free opt-out) | s.27 |
| Children | Under-16 data, guardian consent | ss.5, 56, Sch II |

## Install

**Personal (all projects):**
```bash
git clone https://github.com/amlsampath/pdpa-lk-compliance ~/.claude/skills/pdpa-lk-compliance
```
**Single project:**
```bash
git clone https://github.com/amlsampath/pdpa-lk-compliance .claude/skills/pdpa-lk-compliance
```

## Use

In Claude Code, from your project root, ask for example:

- "Run a PDPA Sri Lanka compliance audit on this project."
- "Is this app aligned with the Sri Lankan Personal Data Protection Act? What must I change?"
- `/pdpa-lk-compliance`

Claude will read the whole codebase, trace how personal data flows, evaluate all 26 criteria, and produce a **visual HTML report** (`PDPA_REPORT.html`): the overall percentage with a one-line verdict, a "Start here" list of the top three fixes, and every problem as a tap-to-open row (what is wrong, how to fix it, why it matters, what the law says). Print the page to save a PDF. Then it asks whether you want a **detailed fix prompt**. If you say yes, it writes `FIX_PROMPT.md`: every task with the evidence, required changes, acceptance criteria and questions for you. You review and edit it (untick tasks, answer questions), say "Run FIX_PROMPT.md", and only then does it change your code. It works on a separate branch, records your tests as a baseline first, asks you before anything risky (deleting data, schema or API changes, vendors, authentication), checks what each change could affect, makes one small reversible change per task, re-runs the checks, and stops and undoes the task if anything that worked before now fails. Then it re-generates the report with the new percentage.

### What the report looks like

Below is a real run of the skill on **Kottu Run · Food Delivery Platform**, an example Sri Lankan food-delivery API (Node.js, PostgreSQL, Terraform) with privacy problems that are common in real projects. Claude read all 13 files, traced 6 data flows and gave it a **21% readiness score**. Kottu Run is fictional. The screenshots show the original layout. The linked HTML and fix prompt use the amended criteria.

<p align="center">
  <img src="docs/report-overview.png" alt="PDPA report overview: 21% score, verdict, counts and the top three fixes" width="640">
</p>

Each problem opens to show what is wrong, where it is in your code, how to fix it, why it matters and what the law says:

<p align="center">
  <img src="docs/report-detail.png" alt="An expanded finding: Protecting data from leaks" width="640">
</p>

Full results: [report](examples/kottu-run-report.html) · [fix prompt](examples/kottu-run-fix-prompt.md) · [findings](examples/kottu-run-findings.json). (GitHub shows HTML as source; download it or use a raw HTML preview to see it rendered.)

You can also run the scanner alone (Python 3, standard library only; read-only, no network):
```bash
python3 scripts/scan_pii.py /path/to/project --format markdown
```

## Layout

```
SKILL.md                         workflow
references/criteria.md           the 26 criteria with Act section references
references/act-coverage.md       section-by-section proof that the whole Act is covered
references/code-signals.md       what to look for in code/config
references/remediation-patterns.md  concrete fixes
references/report-template.md    optional Markdown report format
scripts/scan_pii.py              heuristic scanner
scripts/render_report.py         findings.json -> visual HTML report
scripts/render_fix_prompt.py     findings.json -> detailed, editable FIX_PROMPT.md
references/findings-schema.md    the JSON the auditor writes
examples/sample-report.html      what the report looks like
examples/sample-fix-prompt.md    what the fix prompt looks like
examples/kottu-run-findings.json audit of the Kottu Run example
examples/kottu-run-report.html   the report rendered from it
examples/kottu-run-fix-prompt.md the fix prompt rendered from it
docs/                            README screenshots
```

## Contributing

Issues and PRs welcome, especially: updates when the Authority publishes rules/regulations, extra stack-specific signals, and corrections against the official text (cite the section).

## License

MIT. The Act itself is a Government of Sri Lanka publication; this repo contains paraphrased summaries, not the gazette text.

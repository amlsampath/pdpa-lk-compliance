# Remediation Patterns

Concrete changes to align a project with the PDPA. Adapt to the project's stack; propose, then implement only when approved.

## 1. Personal-data inventory (ROPA)
Create `docs/privacy/data-inventory.md` (or CSV) with columns: field/table, category, special-category?, data subjects, purpose, legal basis, source, recipients/processors, location/region, retention, security controls. Keep it in the repo and update with schema changes (add a PR checklist item).

## 2. Consent management (C03, C13, C23; Schedule III)
- Table `consent_records(id, user_id, purpose, granted bool, policy_version, text_hash, channel, created_at)`; append-only, never overwrite. The controller must be able to *demonstrate* consent (Sch III(a)).
- Separate, unticked toggle per purpose (marketing, analytics, personalisation), clearly distinguishable from other text, in plain language. Never bundle with ToS acceptance or make the service conditional on unnecessary consent (Sch III(b),(c)).
- Gate non-essential SDKs/scripts behind consent (load after opt-in; default off).
- Before consent, tell the user it can be withdrawn at any time (Sch III(d)). Settings page to withdraw; propagate to mail lists, analytics and processors.

## 3. Privacy notice (C10; s.11, Schedule V)
Provide the notice at the time of collection, linked at every collection point, covering Schedule V item 1(a)–(m): controller identity/contact, DPO contact, purposes + legal basis, legitimate interest if used, categories, consent-withdrawal right and procedure, recipients, cross-border transfers, retention period or criteria, rights and how to exercise them, right to complain to the Authority, whether provision is mandatory + consequences, automated decision-making logic. For indirectly obtained data add the source (Sch V 4–5). Keep it consistent with the inventory. Offer Sinhala and Tamil versions where the audience warrants.

## 4. Data-subject rights endpoints (C12–C17; ss.13–19)
- `GET /me/data-export` → JSON/CSV of all personal data (include data from related tables and processors where feasible).
- `PATCH /me` for rectification.
- `DELETE /me` → hard delete or irreversible anonymisation across DB, caches, search index, object storage, analytics; queue deletion at processors; document backup expiry; keep only legally required records (e.g. tax) with justification.
- `POST /me/objection` or preference toggles for marketing/profiling.
- Internal rights-request log: track receipt and verification dates, with the initial deadline **one month from receipt**. Record extension reasons, notify before the initial deadline and cap the total at three months from receipt. Log the written outcome, refusal reasons and appeal information. Handle covered requests free of charge unless applicable DPA rules allow a fee. Treat implementation as readiness work pending Part II commencement.

## 5. Retention (C08; s.9)
- Define a retention period per data category in the inventory.
- Scheduled job that hard-deletes/anonymises expired data; TTL indexes; storage lifecycle rules on buckets and log sinks; inactive-account purge with prior notice.

## 6. Security baseline (C09; s.10)
- TLS everywhere, HSTS; encrypt at rest; application-level encryption for sensitive fields (NIC, health, financial, biometrics) using a KMS-managed key.
- Passwords: argon2id or bcrypt; never reversible.
- Secrets in a secret manager; rotate anything ever committed.
- RBAC + ownership checks on every personal-data endpoint; MFA for admin; audit log of access to personal data.
- Log redaction middleware (strip emails, phones, NIC, tokens); keep PII out of URLs and error trackers (Sentry `beforeSend` scrubbing).
- Backups encrypted, access-controlled, with defined expiry.

## 7. Minimisation (C06; s.7)
Remove unneeded required fields; use DTO/response projections; pseudonymise IDs for analytics; truncate IP addresses; avoid collecting NIC or DOB unless a defined purpose requires it; store age band instead of birthdate if sufficient.

## 8. Third parties and transfers (C19, C22; ss.21–22, 26)
- Maintain a vendor register: vendor, data sent, purpose, region, contract/DPA, transfer safeguard.
- For each transfer, document the applicable statutory obligations and instrument specified by the Authority for binding, enforceable recipient safeguards (ss.26(1)–(2)), or the applicable s.26(3) circumstance. Check prescribed restrictions on public-authority transfers (ss.26(4)–(5)) and disclose transfers in the privacy notice.
- Processor contracts must cover subject-matter, duration, nature/purpose, data types, data-subject categories, controller obligations (s.21(1)(b)); instructions in writing, staff confidentiality, audit support, erase/return at end (s.22).
- Configure SDKs to minimise data (disable advertising ID, IP anonymisation, no PII in events).

## 9. Breach response (C20, C11; ss.23, 12(1)(f))
Runbook: detect → contain → assess risk → notify the Authority in the form/manner/time set by current rules (confirm; the Act itself sets no fixed hours) → notify affected individuals if high risk → document in breach register → post-mortem. Include template notices and a named incident owner. Ensure logging suffices to scope a breach.

## 10. Special categories and children (C04, C24; Schedule II)
- Explicit, separate consent screen; field-level encryption; narrow access; shorter retention.
- Age gate at 16 (a child is under 16); parent/guardian consent flow; disable ads/profiling for children; do not rely on legitimate interest for children.

## 11. Automated decisions (C17; s.18)
Log inputs and outcome, show an explanation, provide "request human review" action, and track reviews.

## 12. Governance docs (C11, C18, C21; ss.12, 20, 24)
Templates to create: `docs/privacy/` → `dpia.md` (seek DPO assistance, record safeguards, repeat on change, submit on written request and track consultation required by s.25(7)), `breach-runbook.md`, `rights-procedure.md`, `vendor-register.md`, `dpo.md` (appointment or external service agreement, responsibilities and contact details). Add a privacy checklist to PR templates.

## 13. Solicited messages (C23; s.27)
Opt-in with Schedule III-grade consent for email/SMS/push/WhatsApp promotions; free opt-out instructions at collection and in every message; identify the sender and any third party on whose behalf the message is sent; honour a suppression list.

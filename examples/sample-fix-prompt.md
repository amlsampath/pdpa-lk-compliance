# Fix plan for Demo Shop (sample): PDPA (Sri Lanka) alignment

_Generated 2026-12-04 from the audit findings. **Review and edit this file, then tell Claude to run it.** Untick (`[ ]`) any task you do not want, and answer the questions near the end._

## 1. Goal

Bring **Demo Shop (sample)** into alignment with Sri Lanka's Personal Data Protection Act, No. 9 of 2022 by fixing the 9 gaps below, without changing what the product does for its users.

## 2. Rules for whoever executes this

- Work only on the tasks ticked `[x]` below. Do not add features or refactor unrelated code.
- One task at a time, in the order listed. Keep each change small and reviewable (one commit or one clearly separated diff per task).
- Before editing, read the files named in each task and confirm the problem still exists. If it does not, say so and skip it.
- Never copy real personal data, secrets or `.env` values into code, commits, logs or reports. Use fake data in tests.
- Do not weaken security, remove tests, or disable checks to make something pass.
- If a task needs a decision only the organisation can make (retention periods, vendor contracts, DPO), stop and ask instead of guessing.
- After each task: run the project's tests/linters, show a short summary of what changed (files and why), and check the task's acceptance criteria.
- At the end: re-run the audit scanner, update the findings file, and regenerate the HTML report so the percentage reflects the fixes.
- Section numbers refer to the Act as certified on 19 March 2022. Where the Act leaves detail to rules (breach timing, DPO/DPIA thresholds, adequate countries, fees), do not invent numbers; leave a clearly marked TODO and ask.

## 3. Tasks

### Task 1: Sensitive (special-category) data (C04, s.5(b), Sch. II)
- [x] **Include this task** · Severity: **Critical** · Status: Not met · Effort: M

**What is wrong:** Selfie and NIC photos are stored unencrypted in a public bucket.

**Where:**
- `infra/storage.tf:9`
- `api/kyc.js:55`

**Change required:**
1. Make the bucket private
2. Encrypt at rest and restrict access
3. Add explicit consent screen for biometric data

**Done when (acceptance criteria):**
- [ ] Special-category data has a Schedule II condition (explicit consent or other) recorded
- [ ] It is encrypted at rest and readable only by roles that need it
- [ ] Any public exposure is removed and verified

### Task 2: Security of personal data (C09, s.10)
- [x] **Include this task** · Severity: **Critical** · Status: Not met · Effort: M

**What is wrong:** Passwords use unsalted MD5; an API secret is hardcoded; request bodies (with email) are logged.

**Where:**
- `api/auth.js:41`
- `api/config.js:3`
- `api/log.js:12`

**Change required:**
1. Use argon2id
2. Move secrets to a secret manager and rotate
3. Redact PII in logs

**Done when (acceptance criteria):**
- [ ] Passwords use argon2id/bcrypt; no hardcoded secrets remain (rotate any that were committed)
- [ ] Personal data is not written to logs, URLs or error trackers
- [ ] TLS is enforced; storage is private; access follows least privilege

### Task 3: Lawful basis for collecting data (C02, s.5, Sch. I)
- [x] **Include this task** · Severity: **High** · Status: Not met · Effort: S

**What is wrong:** Phone numbers and birth dates are collected at signup with no recorded legal basis.

**Where:**
- `src/signup.ts:41`
- `db/schema.sql:12`

**Change required:**
1. Map each field to a Schedule I condition in a data inventory
2. Drop date of birth unless a purpose needs it

**Done when (acceptance criteria):**
- [ ] Every personal-data field/flow is mapped to a Schedule I condition in a data inventory file
- [ ] No field is collected without a documented condition

### Task 4: Valid, provable consent (C03, s.5(c), Sch. III)
- [x] **Include this task** · Severity: **High** · Status: Not met · Effort: M

**What is wrong:** One pre-ticked box bundles terms, marketing and analytics. No consent record is stored.

**Where:**
- `web/Signup.vue:88`

**Change required:**
1. Separate unticked toggles per purpose
2. Create an append-only consent_records table

**Done when (acceptance criteria):**
- [ ] Each consent purpose has its own unticked control
- [ ] A consent record (who, when, purpose, policy version) is stored for every grant and withdrawal
- [ ] Withdrawal is as easy as giving consent and is told to the user before they consent

### Task 5: Erasure (C15, s.16)
- [x] **Include this task** · Severity: **High** · Status: Not met · Effort: L

**What is wrong:** Accounts are only soft-deleted (deleted_at); no data is ever removed.

**Where:**
- `api/users.js:120`

**Change required:**
1. Hard-delete or anonymise across DB, storage, analytics
2. Queue deletion at vendors

**Done when (acceptance criteria):**
- [ ] Deletion removes or irreversibly anonymises data in DB, files, caches, search, analytics and vendors (test with a dummy user)
- [ ] Backup expiry is documented

### Task 6: Processors and vendors (C19, ss.21–22)
- [x] **Include this task** · Severity: **High** · Status: Not met · Effort: M

**What is wrong:** Analytics and email SDKs receive user emails with no contract on record.

**Where:**
- `web/index.html:7`
- `api/mail.js:3`

**Change required:**
1. Sign written processor contracts
2. Send pseudonymous IDs

**Done when (acceptance criteria):**
- [ ] Every vendor receiving personal data is listed with a written contract and the minimum data sent

### Task 7: Privacy notice (C10, s.11, Sch. V)
- [x] **Include this task** · Severity: **Medium** · Status: Partly met · Effort: S

**What is wrong:** A privacy page exists but omits retention periods, recipients and the right to complain to the Authority.

**Where:**
- `web/privacy.html`

**Change required:**
1. Cover every Schedule V item

**Done when (acceptance criteria):**
- [ ] A privacy notice covers every Schedule V item and is linked at every collection point
- [ ] The notice matches what the code actually does

### Task 8: Cross-border transfers (C22, s.26)
- [x] **Include this task** · Severity: **Medium** · Status: Partly met · Effort: M

**What is wrong:** Hosting and email vendor are outside Sri Lanka; no transfer basis recorded.

**Where:**
- `infra/main.tf:5`

**Change required:**
1. Record the s.26 basis per destination
2. Prefer adequate or contractual safeguards

**Done when (acceptance criteria):**
- [ ] Each foreign destination has a recorded s.26 basis (adequacy decision, specified safeguard instrument, or explicit informed consent) and is disclosed in the notice

### Task 9: Working with the Authority (C26, ss.17(3), 25, 32, 35)
- [x] **Include this task** · Severity: **Medium** · Status: Partly met · Effort: S

**What is wrong:** No named contact or procedure for Authority requests; refusal and processing records are not kept.

**Change required:**
1. Name a contact and write a short procedure
2. Keep refusal reasons and processing records retrievable

**Done when (acceptance criteria):**
- [ ] A named contact and procedure exist for Authority requests
- [ ] Refusal records, processing records and DPIAs can be produced on request

## 4. Not code: needs a person or the organisation

Claude will not attempt these; it can draft documents if you ask.

- [ ] Decide whether a DPO is required and publish contact details (C18)
- [ ] Prepare a breach response plan and owner (C20)
- [ ] Run a DPIA before launching behavioural profiling (C21)

## 5. Questions for you before starting

Write your answer after each question. Leave blank to let Claude choose a sensible default and tell you what it chose.

1. Which environments may be changed (local only, or also staging/production configs)?
   Answer: 
2. Are database migrations allowed, and may data be deleted or anonymised for erasure and retention tasks?
   Answer: 
3. Languages needed for the consent screens and privacy notice (English, Sinhala, Tamil)?
   Answer: 
4. Which vendors/regions are fixed and which can be replaced?
   Answer: 
5. Retention period per data category (for example accounts, logs, backups):
   Answer: 
6. Should changes be committed to a new branch for review, or left uncommitted in the working tree?
   Answer: 
7. Anything in the task list that must NOT be touched?
   Answer: 

## 6. Start

When you have reviewed this file, tell Claude: **"Run FIX_PROMPT.md"**. Claude will confirm the ticked tasks, then implement them one by one using the rules above.

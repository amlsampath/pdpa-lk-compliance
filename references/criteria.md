# PDPA (Sri Lanka) – Audit Criteria

Sources: [Personal Data Protection Act, No. 9 of 2022](https://documents.gov.lk/view/acts/2022/3/09-2022_E.pdf), as amended by [Act No. 22 of 2025](https://documents.gov.lk/view/acts/2025/10/22-2025_E.pdf). References are to the amended principal Act unless stated otherwise.

The Act delegates detail in two different ways. **Rules** are made by the Data Protection Authority (s.52); **regulations** are made by the Minister with the Authority's concurrence (s.53), and "prescribed" in the Act means "prescribed by regulations" (s.56). A criterion marked *delegated* needs the current rules or regulations before you state a hard threshold; see "Who fills in the detail" at the end of this file.

**Commencement (s.1):** The amended Act provides for commencement by gazetted Order. [Gazette Extraordinary No. 2498/16 of 22 July 2026](https://documents.gov.lk/api/content-file-proxy?file=%2Fextra-gazette-content%2F2498-16_E_1785745588.pdf) appoints **1 January 2027** for sections 2 and 3 and Parts I and III. In its [16 November 2026 implementation update](https://www.dpa.gov.lk/Background), the DPA identifies Part V and Parts VI, VIII, IX and X as already in operation, and Parts II (rights, including s.17), IV (solicited messages) and VII (penalties) as awaiting commencement. Gazette No. 2427/34 removed the earlier 18 March 2025 start date for Parts I, II, III and VII. Check the [DPA’s published Gazettes](https://www.dpa.gov.lk/guidelines) and subsequent Orders as of the audit date. Report gaps under pending provisions as readiness gaps.

"Written" includes a document written manually or electronically (s.56), so rights requests made by email or web form count as written requests.

Terms (s.56): *personal data* = any information that identifies a person directly or indirectly (name, ID number, financial data, location data, online identifier, or factors of physical/physiological/genetic/psychological/economic/cultural/social identity). *Data subject* includes deceased persons. *Child* = under 16. *Processing* = any operation (collection, storage, alteration, retrieval, disclosure, transmission, erasure…). *Controller* (any natural or legal person, public authority, public corporation, NGO, agency or other body) decides purposes and means; *processor* acts on the controller's behalf and is a separate entity (employees and internal departments are not processors).

*Public authority* means a Ministry, Department, Provincial Council, local authority, or Ministry or Department of a Provincial Council. It excludes public corporations and companies incorporated under the Companies Act, No. 7 of 2007. *Cross-border data flow* is movement of personal data out of Sri Lanka for processing in a third country, meaning any other country or territory (s.56).

"How to check" = what to look for in the project. Status rules are in SKILL.md.

---

## A. Scope

### C01 – Applicability (s.2, s.3)
Applies where processing takes place wholly or partly in Sri Lanka, **or** the controller/processor is domiciled/resident or incorporated in Sri Lanka, **or** offers goods/services to data subjects in Sri Lanka (including specific targeting), **or** specifically monitors the behaviour of data subjects in Sri Lanka (including profiling). Does not apply to purely personal/household processing or to non-personal data. The Act prevails over inconsistent laws (s.3). "Sri Lanka" here (s.56) includes territorial waters and airspace, Sri Lankan-registered ships and aircraft, and Sri Lankan missions abroad and premises under Government control abroad.
- The Authority may define by rules what counts as "specific targeting" and "specific monitoring" (s.2(2)). Where another law governs a public authority, it may process under that law only so far as data protection is consistent with this Act (s.3(1) proviso).
- Exemptions, restrictions or derogations are allowed only if set out in law and respecting the essence of fundamental rights and freedoms as a necessary and proportionate measure in a democratic society, for national security, defence, public safety/health, financial-system stability, judicial independence, preventing/prosecuting crime, executing criminal penalties, or protecting others' rights such as freedom of expression and the right to information (s.40). Do not assume an exemption without a specific law.
- Check: Sri Lankan users/market (si/ta locales, LKR, +94 numbers, SL payment gateways, SL hosting), company registration, analytics of SL visitors.

## B. Controller obligations – Part I (ss.4–12)

### C02 – Lawful processing (s.4, s.5(a), Schedule I)
Each processing activity must meet at least one Schedule I condition (s.5(a)): (a) consent; (b) contract necessity/pre-contract steps; (c) legal obligation; (d) emergency threatening life/health/safety; (e) public interest, or exercising powers, functions or duties under written law including any government circular, direction or code; (f) legitimate interests of controller or third party unless overridden by data-subject interests (especially a child). Legitimate interest includes client/service relationships, reasonable expectation, fraud prevention, network/information security (Sch I(h)).
- Check: every field/flow mapped to a condition; marketing, analytics, profiling, data sharing with partners.
- "Public interest" for Sch I(e) includes health purposes (public health, social protection, management of health-care services), control of communicable diseases and other serious health threats, and processing by official authorities to achieve purposes set by law (Sch I(g)).
- **Criminal-investigation data (s.5(d), Schedule IV):** processing relating to lawful investigations of offences or related security measures must follow the applicable written law (for example the Code of Criminal Procedure Act, No. 15 of 1979) with appropriate safeguards; further safeguard conditions may be prescribed. Relevant to police/legal-tech, background-check, fraud-investigation and compliance tools.
- Reading of s.5: limbs (a)–(d) are joined by "or", but limb (b) applies "in the case of" special categories and limb (c) "in the case of" consent-based processing. The cautious reading this skill uses is that special-category data needs a Schedule I condition **and** a Schedule II condition, and consent-based processing also needs every Schedule III condition. Ask counsel if the difference matters.
- Fail if: data collected with no identifiable condition; legitimate interest relied on although the person's interests likely override it (the Act singles out children, Sch I(f)) or for intrusive profiling (a skill heuristic: Sch I(f) does not mention profiling); investigation data used outside the governing law.
- The Minister may amend the Schedule I–IV conditions by regulation (s.53(2)(a)); re-check the current text.

### C03 – Consent conditions (s.5(c), Schedule III; "consent" in s.56)
Consent = freely given, specific, informed, unambiguous, by written declaration or affirmative action. When relied on, all Schedule III conditions apply: (a) controller can **demonstrate** consent; (b) a consent request inside a wider written declaration must be **clearly distinguishable** from the other matters, in plain, easily accessible language (a declaration presented this way is not itself an infringement); (c) when judging whether consent is freely given, special consideration is taken of whether a contract or service is made conditional on consent to processing that is not necessary for it; (d) data subject informed **before** consenting that it can be withdrawn at any time.
- Check: consent UI; stored consent evidence (who, when, version/text, purpose); separate toggles; no pre-ticked boxes; ToS not bundled with marketing/analytics consent; withdrawal statement shown at consent time; non-essential trackers not firing before consent.
- Fail if: no consent log; bundled/pre-ticked consent; service gated on consent to processing it does not need (an express factor in judging whether consent was free, Sch III(c)).

### C04 – Special categories of personal data (s.5(b), Schedule II, s.56)
Special categories: racial/ethnic origin (including photographs that may indicate it), political opinions, religious or philosophical beliefs, genetic data, biometric data used for unique identification (facial images, fingerprints, iris), health data, sex life/sexual orientation, offences/criminal proceedings/convictions, and **data relating to a child**. Needs a Schedule II condition: (a) consent for the purposes the controller specifies at the time of processing (for a child: parent/legal guardian consent), which does not work where another written law prohibits the processing notwithstanding consent; (b) employment/social-security/public-health obligations under written law with safeguards; (c) emergency where subject cannot consent; (d) manifestly made public by the subject; (e) legal claims; (f) written-law/public-interest purpose, necessary and proportionate with safeguards; (g) health-care purposes by a licensed health professional; (h) archiving/research/statistics with safeguards. Schedule III consent conditions also apply to (a). Verify the applicable Schedule II safeguards directly.
- Check: columns/images/models touching these categories (NIC photo or selfie-KYC, face/fingerprint login, medical, religion/ethnicity fields, criminal-record checks, minors).
- Definitions (s.56): *biometric data* = data from technical processing of physical, physiological or behavioural characteristics that allows or confirms unique identification, including facial images, fingerprints ("dactyloscopic data") and iris data; *genetic data* = data on genetic characteristics from analysis of a biological sample; *data concerning health* = data on physical or psychological health, including any information indicating health situation or status.
- *Financial data* (s.56) is broad: any identifier of an account, card or payment instrument issued by a financial institution, any data on the relationship with a financial institution, financial status, credit history and remuneration. It and location data are *personal data* (location data appears as an identifier in the definition of personal data) that need security and a lawful basis, but they are **not** listed as special categories in the Act text.
- Fail if: special-category data without a Schedule II condition, unencrypted, over-retained, or broadly accessible.

### C05 – Purpose limitation (s.6)
Specified, explicit, legitimate purposes; no further processing incompatible with them (archiving in the public interest, scientific/historical research, statistics are deemed compatible, subject to s.10).
- Check: reuse of data for ML training, ads, profiling, sharing with partners beyond the stated purpose; purposes documented per field.
- Fail if: undocumented purposes or secondary use with no new basis/notice (Schedule V item 2 requires notice of further processing).
- Definitions (s.56): *anonymise* = permanent removal of personal identifiers so the data can no longer relate to an identified or identifiable person; *pseudonymisation* = processing so data cannot identify a person without separately kept additional information that is protected. Inference from s.2(3)(b) and these definitions (the Act itself only lists both as security measures in s.10): properly anonymised data is no longer personal data, while pseudonymised data still is. Anonymisation must be permanent.

### C06 – Data minimisation (s.7)
Processed data must be adequate, relevant and proportionate to the purpose.
- Check: mandatory fields not needed (NIC, DOB, address, contacts, precise location, device IDs); over-broad API responses; full request/response logging; excessive third-party SDK payloads.

### C07 – Accuracy (s.8)
Accurate and up to date; reasonable steps to erase or rectify inaccurate/outdated data without undue delay.
- Check: user-editable profile, validation, correction workflow, sync with source systems, stale-data clean-up.

### C08 – Storage limitation (s.9)
Identifiable form kept only as long as necessary for the purposes (longer only for public-interest archiving/research/statistics, subject to s.10).
- Check: retention periods defined (also needed for the privacy notice, Sch V 1(i)); TTL/cron purge; soft-delete that never hard-deletes; backup, log and analytics retention; inactive accounts.
- Fail if: indefinite retention with no justification.
- Anonymisation (s.56) can serve as an end-of-life treatment only if identifiers are permanently removed and cannot be re-linked (inference from the definition).

### C09 – Integrity and confidentiality / security (s.10)
Appropriate technical and organisational measures, including encryption, pseudonymisation, anonymisation, access controls "or such other measures as may be prescribed" by regulation, against unauthorised/unlawful processing and loss/destruction/damage. "Encryption" (s.56) means ciphering data with a mathematical algorithm so it is unintelligible to unauthorised users.
- Check: TLS; encryption at rest and field-level encryption for sensitive fields; password hashing (argon2/bcrypt); no hardcoded secrets; RBAC and ownership checks; MFA for admins; audit logging; DB/storage not publicly exposed; backups protected; PII not in logs, URLs or error trackers; dependency/vulnerability hygiene.
- Fail if: plaintext/weak-hashed passwords, hardcoded keys, public buckets, open DB rules, PII in logs.

### C10 – Transparency / privacy notice (s.11, Schedule V)
Provide information in writing/electronically, concise, intelligible, easily accessible, **at the time of collection**: (a) controller identity/contact (and representative); (b) DPO contact; (c) purposes and legal basis; (d) the legitimate interest, if relied on; (e) categories of data; (f) right and procedure to withdraw consent; (g) recipients/third parties; (h) cross-border transfers; (i) retention period or criteria; (j) data-subject rights and how to exercise them; (k) right to complain to the Authority; (l) whether provision is statutory/contractual/mandatory and consequences of refusing; (m) automated decision-making/profiling, with meaningful information about the logic and consequences. If data is obtained indirectly: also the source and whether it was public, provided within a reasonable time and at the latest within one month, or at first communication/disclosure (Sch V items 4–5). Also notify the outcome of rights requests (s.11(b)).
- The notice may be skipped only where the person already has the information, where it is impossible or a disproportionate effort (archiving/research/statistics, with safeguards and public availability), where a law requires the collection/disclosure with safeguards, or where professional privilege or secrecy law applies (Sch V items 3 and 6). The Authority can direct controllers to comply with ss.11 and 13 per Schedule V (s.33(a)) and to publish terms (s.32(c)).
- Notices in several languages should say the same thing. (For the Act itself, the Sinhala text prevails over the Tamil text, s.57.)
- Check: privacy notice exists, linked at every collection point, matches real data flows, lists all items a–m.
- Fail if: missing, generic, or inconsistent with code; shown only after collection.

### C11 – Accountability / Data Protection Management Programme (s.12)
Controller must run internal controls and procedures ("Data Protection Management Programme") that: keep catalogued records demonstrating compliance with ss.5–11; are scaled to the structure, volume and sensitivity of processing; include DPIA-based safeguards (s.24); are part of governance; include internal oversight; provide a mechanism to receive complaints, conduct inquiries and **identify personal data breaches**; are updated through periodic monitoring; and facilitate data-subject rights (ss.13–16, 18). The Authority weighs the programme's effectiveness when setting penalties (s.39(c)).
- Check: data inventory/ROPA, policies, ownership, complaint channel, audit logging, review cadence, training.
- Fail if: no documented records or procedures.
- Third party (s.56) = anyone other than the data subject, controller, processor and persons under their direct authority; recipient = anyone to whom data is disclosed, including a public authority. List both in the notice and the data inventory.
- Staff capacity-building is part of the DPO's role (s.20(5)(c)) and the Authority promotes training (s.33(d)); keep a record of staff training.
- Note: the Authority may issue guidelines on the programme (s.51A) and may direct controllers to implement it (s.33(e)).

## C. Data-subject rights – Part II (ss.13–19)

### C12 – Right of access (s.13)
On written request, confirm whether personal data is processed and provide the Schedule V information (and the data).
- Check: export/access endpoint or documented back-office procedure covering all stores, including processors.

### C13 – Withdrawal of consent and right to refrain from processing (s.14)
Consent-based processing (Sch I(a)/II(a)) must be withdrawable at any time on written request (past processing stays lawful). Data subjects can also request that processing stop where based on public interest/official task or legitimate interest (Sch I(e), (f); Sch II(f)).
- Check: preferences/withdraw UI or procedure; propagation to mailing lists, analytics, processors; objection handling for legitimate-interest processing (e.g., profiling).

### C14 – Rectification / completion (s.15)
Rectify or complete inaccurate/incomplete data on written request without undue delay (no duty to collect extra data not needed for the purpose; where the law or a court requires the data to be kept as evidence, the controller must not process it further without rectifying it).
- Check: profile editing; support workflow; propagation to copies and processors.

### C15 – Right to erasure (s.16)
Erase on written request where: processing contravenes ss.5–11; consent is withdrawn; or erasure is required by law/court order.
- Check: real deletion/anonymisation across DB, replicas, caches, search indexes, object storage, analytics, logs, processors; backup expiry documented.
- Fail if: only soft-delete, or no deletion path.

### C16 – Handling of rights requests and appeals (ss.17, 19)
For written requests under ss.13–16 and 18, tell the data subject in writing, without undue delay and within **one month of receipt**, whether the request was granted or refused. Give reasons for refusal unless written law prohibits disclosure, and explain the right to appeal to the Authority.
- Where an extension is needed for stated reasons, notify the data subject before the initial month expires. The extension can add up to two months, with a maximum of three months from receipt (s.17(1A)–(1B)).
- Requests are free of charge, subject to any DPA rules specifying when a fee may be charged (s.17(6)). The DPA still lists its October 2024 fee proposal under consultation drafts. Verify any later fee rule under amended s.17(6) before treating a charge as permitted. Refusal grounds are limited (s.17(2)): national security, public order, legal inquiries, crime prevention, rights of others, technical or operational feasibility, inability to verify identity, or a legal requirement to process. Record refusal reasons and submit them to the Authority on written request (s.17(3)).
- The controller may ask for additional information to verify identity. A parent or person with parental authority or guardianship for a minor, a court-appointed guardian or administrator for an unfit data subject, a representative authorised in writing, or an heir within ten years of death may act under s.17(5), subject to the prescribed procedure.
- A refusal may be appealed in the prescribed form, manner and period. The Authority communicates its determination to both parties, with reasons if it disallows the appeal. When the Authority allows an appeal, the controller must implement its decision within the time set and report the steps taken to the data subject and the Authority (s.19(4)).
- Check: intake channel, receipt dates, identity verification, due dates, extension reasons and notices, refusal log, appeal information, representative handling and any applicable fee rules.


### C17 – Automated decision-making (s.18)
Subject to s.19, data subjects may request review of decisions based **solely** on automated processing (processing with no manual involvement, s.56) that create or are likely to create an irreversible and continuous impact on their rights and freedoms under the Constitution or any written law. A refusal to review can be appealed to the Authority (s.19(1)(f)). Exceptions: authorised by law or by the Authority, based on consent, or necessary for a contract (the contract exception does not apply to special categories); safeguards specified by Authority rules apply. Schedule V(m) also requires disclosing such processing and its logic in the notice.
- "Profiling" (s.56) = processing to evaluate, analyse or predict a person's work performance, economic situation, health, preferences, interests, credibility, behaviour, habits, location or movements. The Authority may make rules on profiling and automated decision-making (s.33(p)).
- Check: scoring, auto-approval/rejection, automated bans, profiling with significant effect; availability of human review.

## D. Controllers and processors – Part III (ss.20–26)

### C18 – Data Protection Officer (s.20)
Section 20(1)(a) covers processing by Ministries and government departments, with the exception for the judiciary acting in its judicial capacity. Under s.20(1)(b), check whether core activities involve regular and systematic monitoring or special-category processing at prescribed scales, or processing in risk-of-harm categories determined by DPA guidelines. Apply the relevant trigger to each controller or processor. [DPA Circular 01/2026, paras. 3.1–3.5](https://dpa.gov.lk/media/DPA_Circular_012026_E.pdf) explains that public corporations and government-owned companies should assess their processing under s.20(1)(b). It also calls for public-sector bodies required to appoint a DPO to make contact details accessible on their official website and communicate the officer’s name and contact details to the DPA.
- A DPO can be an external third party who fulfils the duties under s.20(5) (s.56). Check prescribed qualifications, any shared appointment under s.20(3), and whether contact details are published and communicated to the Authority. The role includes advising on obligations and compliance, training staff, advising on DPIAs and cooperating with the Authority.
- Check: documented appointment or service agreement, privacy notice, and responsibility for DPO duties. Verify organisational evidence.


### C19 – Processors, sub-processors, joint controllers (ss.21–22)
Use only processors providing appropriate technical/organisational measures, bound by a contract (or law) setting out subject-matter, duration, nature and purpose, data types, data-subject categories, and controller obligations. Processors act only on written instructions, bind staff to confidentiality, support audits, and erase/return data at the end of services; a processor that exceeds instructions or decides purposes is treated as a controller; sub-processors are bound equally and the processor is liable for them. Joint controllers share responsibility. "Personnel" bound to confidentiality means any employee, consultant, agent, affiliate or contracted person of the processor (s.22(5)).
- Check: inventory of every SDK/API/SaaS receiving personal data (analytics, crash reporting, ads, email/SMS, payments, support chat, cloud, CDN); written contracts/DPAs; data minimised per vendor.
- Fail if: third-party receives personal data with no contract, or vendor used for its own purposes.

### C20 – Personal data breach notification (s.23)
Notify the Authority of a personal data breach in the form, manner and **time set by rules**. Rules made by the Authority specify (a) when the Authority must be notified, (b) when affected data subjects must be notified, and (c) the form, manner and content of the notice (s.23(2)). The Act itself states no fixed hour limit; do not assert one. "Personal data breach" = accidental or unlawful destruction, loss, alteration, unauthorised disclosure of or access to personal data (s.56).
- Check: incident-response runbook, breach register, detection/alerting, notification templates, logs sufficient to scope a breach, named owner (also needed by s.12(1)(f)).

### C21 – Data protection impact assessment (ss.24–25)
Carry out a DPIA before processing covered by s.24(1), including systematic and extensive evaluation of personal or special-category data (including profiling), systematic monitoring of publicly accessible areas or telecom networks, and other processing specified by rules. Seek the DPO's assistance, document safeguards, and repeat the assessment when the methodology, technology or process changes.
- Mitigate identified risks to rights under the Act before processing (s.25(1)). Submit the DPIA and related information when the Authority requests them in writing (s.24(5)).
- Consult the Authority for s.24(1) processing in relation to national security, public order and public health (s.25(7)). The amendment repealed s.25(2)–(6), including the general residual-risk consultation provision.
- Check: profiling, large-scale tracking, CCTV or face recognition, behavioural analytics and location tracking. Verify the current DPIA, safeguards, and any applicable consultation record. The DPA lists the DPIA form and manner regulations as a consultation draft.

### C22 – Cross-border data flows (s.26)
- For the ordinary transfer route, controllers and processors must comply with Parts I and II and ss.20–25 as applicable (s.26(1)). Adopt instruments specified by an Authority directive under ss.26(2) and 33(c) to secure binding, enforceable commitments from the recipient that protect data-subject rights and remedies.
- Section 26(3) also allows transfers in specified circumstances: explicit consent after disclosure of transfer risks, contract necessity or requested pre-contract steps, legal claims, Schedule I public interest, the emergency or guardian-incapacity circumstances in s.26(3)(e), mere transit through Sri Lanka, or other prescribed conditions. Record the circumstance and evidence if relied on. Section 26(3) expressly derogates from s.26(1). Verify how any final directive applies to that transfer before treating it as exempt from s.26(2).
- A public authority acting as controller or processor must keep any data categories prescribed under s.26(5) out of cross-border flows (s.26(4)). Apply that restriction when assessing either transfer route. The Minister may prescribe categories on a request by the DPA or a public authority acting as controller or processor, in consultation with the relevant statutory or regulatory body. [DPA Circular 01/2026, para. 4.6](https://dpa.gov.lk/media/DPA_Circular_012026_E.pdf) discusses access to global cloud services subject to the amended requirements. The circular supersedes Circular 01/2024 and points to the consultation draft for examples of instruments.
- **Publication check (14 December 2026):** The [DPA downloads page](https://www.dpa.gov.lk/guidelines) still labels the October 2024 transfer instrument text a draft under the former s.26(4). The amended instrument power is in s.26(2). No final instrument directive or prescribed s.26(5) categories were located in the official sources reviewed. Verify both at audit time and use draft terms for preparation only.
- Check: cloud regions, CDN, backups, analytics, email, SMS, support and SDK endpoints outside Sri Lanka. Trace the data categories, recipients and destinations, document the applicable transfer route and recipient safeguards, and check disclosure in the privacy notice (Sch V 1(h)).
- Fail if: a transfer lacks an applicable route or involves a prescribed restricted category at a public authority. Where final instruments or categories cannot be verified, record the uncertainty in the finding.


## E. Marketing – Part IV (s.27)

### C23 – Solicited messages (s.27)
Postal, telecom, electronic or similar messages promoting goods, services or any person/entity may be sent only with the recipient's **consent** (Schedule III conditions). At collection **and in every message** provide a **free** way to opt out; tell recipients the nature of the message and the identity of the controller or third party on whose behalf it is sent; follow any code/prefix rules from the Authority (s.27(5)). Covers automated calling and communication systems with or without human intervention.
- Exception (s.27(6)): internet-based advertisements are outside the definition of "message" where the person consented to them in order to obtain a free service from the controller. The consent requirement applies "subject to section 14", so withdrawal ends marketing use. A "message" is any written, electronic, oral, pictorial or video message promoting goods, services or any person or organisation (including the controller).
- Check: newsletter/SMS/push/WhatsApp marketing opt-in evidence; unsubscribe in every message; sender identification; suppression list honoured.

## F. Regulator-facing duties and licensing

### C25 – Licence for identity-management services (s.34)
The Authority may license controllers/processors providing **identity management and related services** to data subjects under any written law, based on its advisory committee's recommendations; categories, criteria, terms, fees and appeals are set by regulation (ss.33(o), 34, 53(2)(d)–(f)). Mostly relevant to national/digital-ID, e-KYC, verification and authentication providers.
- Check: does the project provide identity verification, digital ID, e-KYC or authentication-as-a-service to other parties? If yes, confirm whether a licence category applies and is held.
- Mark N/A with a reason if the project does not provide identity-management services.

### C26 – Cooperation with the Authority (ss.17(3), 25, 32, 33, 35, 38)
Controllers and processors must be able to comply with the Authority's powers: producing records of refused rights requests (s.17(3)); submitting DPIAs and related information on written request (s.24(5)); consulting the Authority for s.24(1) processing in relation to national security, public order and public health (s.25(7)); obeying written directives, which bind from the date of communication (s.35(3)); allowing inspection and inquiry (s.32); paying compensation it orders (s.35(2)(c)). Public authorities sharing data with each other do so under Authority rules via a secure interoperability platform (s.33(n)).
- The Authority may also set standards on data protection, storage, processing and obtaining consent (s.32(q)), recognise certification and certifying bodies (s.32(j); "certifying bodies" in s.56 cover certification of processing and of DPO qualifications), receive complaints, conduct inquiries and impose fines (s.32(e)), examine people under oath (s.32(f)), carry out periodic evaluations of processing procedures including the Data Protection Management Programme (s.32(h)), and enter premises and inspect or seize records where it reasonably believes processing poses an imminent risk to data subjects (s.32(g)). The Act does not make certification a duty; treating it as supporting evidence of diligence is this skill's inference.
- Inquiries (s.35): the Authority may open one on a complaint or its own motion where a controller/processor is engaged in, or about to engage in, unlawful processing, or has breached the Act, rules under s.52(1)(d), (e) or (f), regulations, guidelines or Orders made under it or other law on processing personal data; it must first hear the controller/processor; it may direct them within a prescribed time to cease the conduct, to take corrective steps, and/or to pay compensation to an aggrieved person (s.35(2)).
- Licence monitoring (s.34(4)): the Authority may review licensees' compliance with licence terms.
- Check: a named contact and procedure for regulator requests; the ability to retrieve refusal records, processing records and DPIAs on request; an audit trail; a process to implement a directive within the time given.
- This is mostly organisational; mark N/A only if the project has no controller/processor operator behind it.

## G. Cross-cutting

### C24 – Children's data (ss.5(b), 56, Sch I(f), Sch II(a))
A child is under **16**. Child data is a special category; consent must come from the parent/legal guardian; legitimate interest is unlikely to hold where it is overridden by a child's interests (Sch I(f)); rights are exercised through parents/guardians (s.17(5)).
- Check: age gate, date-of-birth/age/school/grade fields, parental-consent flow, ads/analytics/profiling on child accounts, education or kids' features.
- Fail if: under-16 users can sign up with self-consent. Profiling or advertising to children is a high-risk practice to avoid (a policy judgement, not an express ban in the Act).

---

## Regulator powers and penalties (for context in the report)
- The Authority can inspect, direct compliance, inquire into complaints, order cessation/rectification, and order **compensation** to affected persons (ss.32, 35). Data subjects can appeal refusals to the Authority (s.19), and parties can appeal its decisions to the Court of Appeal within 30 days (s.19(5)); a penalty appeal is within 21 working days and requires depositing a sum equal to the penalty (s.38(7),(9)).
- **Penalty (s.38):** the penalty is triggered by failing to comply with a directive the Authority issued under s.35,  up to **Rs. 10 million per non-compliance**; repeat offenders face an additional penalty of **twice** the amount for the second and each subsequent non-compliance. Directors/officers may be personally liable unless they prove no knowledge or due diligence (s.38(6)). The burden of proof on appeal is on the controller/processor (s.38(10)). Factors (s.39): nature, gravity and duration of the contravention, the processing's scope and purpose, number of people affected and level of damage; mitigation; effectiveness of the s.12 programme; cooperation with the Authority; categories of data affected; whether and how far the controller reported the breach itself; previous non-compliance; and aggravating or mitigating factors such as financial benefit gained or loss avoided. Compensation ordered for the aggrieved person is deducted before the money goes to the Consolidated Fund (s.38(3)); unpaid penalties are recovered through the Magistrate's Court of Colombo (s.38(4)); appeals follow Article 136 revision rules until specific rules exist (s.38(8)).
- Other regulators may take separate action such as licence cancellation (s.38(5)).

## Who fills in the detail (rules vs regulations)

| Delegated to | Matters |
|---|---|
| **Regulations** ("prescribed", Minister with the Authority's concurrence, s.53) | extra security measures (s.10); manner of exercising rights through representatives and heirs (s.17(5)); form, manner and period of appeals and the Authority's decision period (s.19(1),(3)); DPO scale thresholds and qualifications (s.20(1)(b),(2)); form and manner of a DPIA (s.24(1)); restricted public-authority data categories (s.26(5)); other lawful transfer conditions (s.26(3)(g)); safeguards for criminal-investigation processing (Sch IV(c)); licence categories and terms (ss.34(3), 53(2)(d)–(f)); conditions for "appropriate safeguards" for data subjects' rights (s.53(2)(g)); general fees and charges for services (s.53(2)(c)); manner of examination under oath (s.32(f)); inquiry procedure and compliance time limits (s.35(1),(2)); amendments to Schedules I–IV (s.53(2)(a)) |
| **Rules** (Authority, s.52; need Minister approval and Gazette publication, and some go to Parliament) | targeting and monitoring tests (s.2(2)); exceptions to free rights requests (s.17(6)); safeguards for automated decisions (s.18(2)); breach-notification circumstances, timing and form (s.23); additional DPIA triggers (s.24(1)(c)); solicited-message codes (s.27(5)); form and manner of exercising rights and criteria for refusal (s.52(1)(d),(e)); public-authority data sharing (s.33(n)); special categories, profiling and automated-decision rules (s.33(p)) |
| **Guidelines** (Authority) | Data Protection Management Programme (s.51A); DPO risk-of-harm categories (s.20(1)(b)(iii)) |
| **Determined by the Authority itself** | time to give effect to an appeal decision (s.19(4)); instruments specified by an Authority directive for binding recipient commitments (ss.26(2), 33(c)); means of communicating directives (s.35(3)); standards (s.32(q)) |

Note: the Act splits "form and manner of exercising rights" itself: the Authority's rules cover it generally (s.52(1)(d)), while the manner for representatives and heirs is by regulation (s.17(5)).

Rule-making process (s.52): the first rules were due within 36 months of Part V starting; rules under s.52(1)(d)–(f) need public consultation of at least two weeks, Minister approval and Gazette publication, and go to Parliament within three months of publication or are treated as rescinded if not approved. Regulations follow a similar publication and Parliament-approval path (s.53(3)–(5)). So always check the Gazette for what has actually been made.

## Severity guide
- **Critical**: special-category or child data mishandled; plaintext credentials/secrets; no lawful basis for core processing; personal data publicly exposed.
- **High**: no demonstrable consent; no erasure/access path; unsafeguarded foreign transfers; no processor contracts; marketing without consent; no breach process.
- **Medium**: missing retention rules, incomplete notice, undocumented data inventory, no DPIA for profiling.
- **Low**: documentation polish, language availability.

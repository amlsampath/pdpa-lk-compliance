# Act coverage matrix

A section-by-section trace of **Personal Data Protection Act, No. 9 of 2022** (as amended by Act No. 22 of 2025) to the audit criteria in `criteria.md`. Every provision is either mapped to a criterion, or listed as "not auditable in a project" with the reason. Use it to confirm nothing was left out.

Legend: **✔** = checked by criterion · **ctx** = used as context inside a criterion · **org** = organisation/regulator process, not visible in code · **n/a** = administrative provision of the Authority, no obligation on a project.

## Main body

| Section | Subject | Covered by |
|---|---|---|
| 1 | Short title; commencement by gazetted Order | ctx header of criteria.md (every report asks to confirm what is in force) |
| 2(1) | Application: in Sri Lanka / domiciled / incorporated / offering goods or services / monitoring | ✔ C01 |
| 2(2) | Authority may define targeting and monitoring by rules | ctx C01 |
| 2(3) | Exclusions: purely personal/household; non-personal data | ✔ C01 |
| 3 | Act prevails; public authorities under other laws | ctx C01 |
| 4 | Duty to comply with the obligations | ✔ C02–C11 |
| 5(a), Sch I | Lawful processing conditions | ✔ C02 |
| 5(b), Sch II | Special categories conditions | ✔ C04 |
| 5(c), Sch III | Consent conditions | ✔ C03 |
| 5(d), Sch IV | Criminal-investigation processing | ✔ C02 (note) |
| 6 | Purpose limitation; compatible archiving/research | ✔ C05 |
| 7 | Adequate, relevant, proportionate | ✔ C06 |
| 8 | Accuracy | ✔ C07 |
| 9 | Retention limitation | ✔ C08 |
| 10 | Integrity and confidentiality (encryption, pseudonymisation, anonymisation, access control) | ✔ C09 |
| 11, Sch V | Transparency / privacy notice; inform of request decisions | ✔ C10, C16 |
| 12 | Data Protection Management Programme | ✔ C11 |
| 13 | Right of access | ✔ C12 |
| 14(1) | Withdraw consent | ✔ C13 |
| 14(2) | Refrain from processing (public interest / legitimate interest) | ✔ C13 |
| 15 | Rectify / complete (+ evidentiary provisos) | ✔ C14 |
| 16 | Erasure | ✔ C15 |
| 17 | One-month response, extension, appeal information, refusal records, identity checks, representatives, heirs (10 years), free requests subject to DPA rules | ✔ C16 |
| 18 | Automated decision-making review and exceptions | ✔ C17 |
| 19 | Appeal to the Authority; Court of Appeal | ✔ C16, ctx C26 |
| 20 | Data Protection Officer | ✔ C18 |
| 21 | Processor contracts; joint controllers | ✔ C19 |
| 22 | Processor duties; sub-processors | ✔ C19 |
| 23 | Breach notification | ✔ C20 |
| 24 | DPIA | ✔ C21 |
| 25 | Risk mitigation; consultation under s.25(7) | ✔ C21, C26 |
| 26 | Cross-border data flows, instruments, exceptions and restricted public-authority data categories | ✔ C22 |
| 27 | Solicited messages, opt-out, sender identity | ✔ C23 |
| 28–31 | Establishment, Board, Chairperson, objects of the Authority | n/a |
| 32 | Powers of the Authority (inspect, direct, inquire, standards, certification) | ✔ C26 (cooperation) |
| 33 | Duties of the Authority (directions on ss.11/13, rules on special categories, messages, profiling, automated decisions; public-authority interoperability) | ✔ C26, ctx C04/C17/C23 |
| 34 | Licences for identity-management services | ✔ C25 |
| 35 | Inquiries and binding directives, compensation | ✔ C26 |
| 36–37 | Director-General, staff | n/a |
| 38 | Penalties (Rs. 10 million per non-compliance; doubled for repeats; officer liability; appeals; burden of proof) | ctx (report "if nothing changes") + C26 |
| 39 | Penalty factors | ctx C11, C26 |
| 40 | Exemptions/derogations only by law, necessary and proportionate | ctx C01 |
| 41–51 | Fund, finance, delegation, protection of acts, scheduled institution | n/a |
| 51A | Authority guidelines, including the Data Protection Management Programme | ctx C11, C18 |
| 52 | Rules, rule-making process | ctx C16 and "Who fills in the detail" table |
| 53 | Regulations and approval process (s.53(2)(b) repealed) | ctx C02, C22, C25 and "Who fills in the detail" table |
| 54–55 | Official secrecy; removal of difficulties | n/a |
| 56 | Definitions | ✔ used throughout (see below) |
| 57 | Sinhala text prevails over Tamil | ctx C10 (equivalent notices) |

## Schedules

| Schedule | Content | Covered by |
|---|---|---|
| I (a)–(h) | Lawful conditions; "public interest" and "legitimate interest" meanings | ✔ C02 |
| II (a)–(h) | Special-category conditions | ✔ C04 |
| III (a)–(d) | Consent conditions | ✔ C03 (also C23) |
| IV (a)–(c) | Criminal-investigation processing | ✔ C02 |
| V items 1–6 | Information to give at collection, indirect collection, exceptions | ✔ C10 |
| VI | Board members’ terms, including the amended Chairperson reference in item 6(2) | n/a |

## Definitions (s.56) and where they matter

| Term | Used in |
|---|---|
| personal data, data subject (incl. deceased), identifiable natural person | C01, C02, C16 (heirs) |
| processing, controller, processor, third party, recipient, personnel (s.22(5)) | C19, C10 |
| consent | C03 |
| special categories; racial/ethnic origin (incl. photographs), genetic, biometric (facial images, fingerprints, iris), health, offences, child (<16) | C04, C24 |
| financial data (defined); location data (named as an identifier in "personal data", not separately defined) | C04, C09 (personal data needing security; not special categories) |
| anonymise, pseudonymisation, encryption | C05, C08, C09 |
| profiling, automated processing | C17, C21 |
| personal data breach | C20 |
| "Sri Lanka" (waters, airspace, ships, missions), "written" (incl. electronic), "prescribed" (regulations), "certifying bodies", "dactyloscopic data" | C01, C12–C16, header, C26, C04 |
| cross-border data flow, third country | C22 |
| public authority | C01, C18, C22, C26 |
| Data Protection Officer (including eligible external third parties) | C18, C21 |
| solicited message (s.27(6)) | C23 |

## Paragraph-level trace

Every enumerated sub-provision, so nothing hides inside a section. Format: provision → criterion.

**Application and lawful basis**
- s.2(1)(a) processing wholly or partly in Sri Lanka → C01; (b)(i) domiciled/resident, (ii) incorporated/established, (iii) offering goods or services incl. specific targeting, (iv) monitoring behaviour incl. profiling → C01
- s.2(3)(a) household exclusion, (b) non-personal data → C01
- s.5(a) Sch I → C02; (b) Sch II → C04; (c) Sch III → C03; (d) Sch IV → C02
- Sch I(a) consent → C02/C03; (b) contract; (c) legal obligation; (d) emergency; (e) public interest or official task; (f) legitimate interests (not overriding, esp. a child); (g)(i)–(iii) public-interest meaning; (h)(i)–(iv) legitimate-interest meaning (client/service relationship, reasonable expectation, fraud prevention, network/information security) → C02
- Sch II(a) consent (child: parent/guardian); (b) employment/social security/public health; (c) emergency; (d) manifestly public; (e) legal claims; (f) written-law/public-interest purpose; (g) health care by licensed professional; (h) archiving/research/statistics → C04
- Sch III(a) demonstrable; (b) distinguishable; (c) not conditional on unnecessary consent; (d) told of withdrawal right → C03
- Sch IV(a)–(c) criminal investigations → C02

**Principles**
- s.6(1)(a)–(c) specified, explicit, legitimate; s.6(2) compatible further use → C05
- s.7(a)–(c) adequate, relevant, proportionate → C06 · s.8(a),(b) accurate, up to date → C07 · s.9 and proviso → C08
- s.10(a) unauthorised/unlawful processing, (b) loss/destruction/damage; measures incl. encryption, pseudonymisation, anonymisation, access controls → C09
- s.11(a) Sch V information, (b) decisions on requests → C10, C16
- s.12(1)(a) catalogued records → C11; (b) scale-appropriate → C11; (c) DPIA safeguards → C21; (d) governance; (e) oversight; (g) periodic monitoring → C11; (f) complaints, inquiries, breach identification → C11, C20; (h) rights facilitation → C12–C15, C17; s.51A Authority guidelines → C11
- Sch V 1(a) controller identity; (b) DPO contact; (c) purposes and basis; (d) legitimate interest; (e) categories; (f) withdrawal; (g) recipients; (h) cross-border; (i) retention; (j) rights; (k) complaint to Authority; (l) mandatory or not and consequences; (m) automated decisions and logic → C10; items 2 (further processing), 3 (already informed), 4–5 (indirect collection and timing), 6(a)–(d) (exceptions) → C10

**Rights**
- s.13(1),(2) → C12 · s.14(1) consent withdrawal, (2) refrain (Sch I(e),(f), Sch II(f)) → C13 · s.15 and two provisos → C14 · s.16(a)–(c) → C15
- s.17(1) written decision within one month of receipt under ss.13–16 or 18; (1A)–(1B) extension and notice; (1C) appeal information; (2) refusal grounds; (3) refusal records; (4) identity checks; (5) representatives and heirs; (6) free by default, with exceptions by DPA rule → C16
- s.18(1) review right; (2)(a)–(d) exceptions; proviso (contract exception excludes special categories) → C17
- s.19(1)(a)–(f) appealable refusals; (2)(a)–(f) lawfulness determinations; (3) determination and reasons; (4) giving effect; (5) Court of Appeal 30 days → C16

**Controllers and processors**
- s.20(1)(a) Ministries and government departments with judicial exception; (b)(i) systematic monitoring, (ii) special categories at scale, (iii) risk-of-harm categories under DPA guidelines; (2) qualifications; (3) group/public-authority sharing; (4) publish and notify Authority; (5)(a)–(e) duties → C18
- s.21(1)(a),(b) processor choice and contract; (2) joint controllers → C19
- s.22(1)(a) written instructions, (b) confidentiality, (c) audits, (d) erase/return; (2) deemed controller; (3),(4) sub-processors; (5) personnel meaning → C19
- s.23(1) notify Authority; (2)(a)–(c) when/how → C20
- s.24(1)(a) systematic evaluation/profiling, (b) monitoring public areas or networks, (c) prescribed activities; (2) contents and mitigation; (3) DPO assistance; (4) fresh assessment on change; (5) submit on written request → C21, C26
- s.25(1) mitigate before processing; (7) mandatory consultation for s.24(1) processing relating to national security, public order and public health. Subsections (2)–(6) repealed → C21, C26
- s.26(1) applicable obligations; (2) DPA-specified instruments; (3)(a) explicit informed consent, (b) contract, (c) legal claims, (d) public interest, (e) emergency or guardian incapacity, (f) transit, (g) other prescribed conditions; (4)–(5) public-authority restrictions for prescribed data → C22

**Marketing**
- s.27(1) consent subject to s.14; (2) Sch III; (3) free opt-out at collection and in each message; (4) disclose nature and sender; (5) codes/prefixes; (6) meaning of message and internet-ad exception → C23

**Regulator**
- s.32(a),(b),(e),(f),(g),(h) inspection, inquiry, examination, evaluation → C26; (c) directions to publish terms → C10, C26; (d) fee reimbursement → C16; (j) certification → C26; (q) standards → C26; (s) rules and guidelines → delegated (see "Who fills in the detail" in criteria.md); (i),(k)–(p),(r),(t) administrative → n/a
- s.33(a) directions on ss.11/13 → C10, C12; (b),(c),(e) monitoring and directives → C26, C11; (d) training → C11; (n) public-authority sharing → C26; (o) licensing committees → C25; (p) rules on special categories, messages, profiling, automated decisions → C04, C23, C17; (f)–(m),(q) → n/a
- s.34(1)–(4) identity-management licences → C25
- s.35(1)–(3) inquiry, directives, compensation, binding effect → C26
- s.38(1)–(10) penalties; s.39(a)–(h) factors → report context and C26
- s.40(a)–(e) permitted exemptions → C01

## Honest limits
- The Act is largely **principles plus delegated detail**. Breach-notification timing, DPO/DPIA requirements, final transfer instruments, public-authority restrictions, fee exceptions, licence categories and some refusal criteria are left to rules/regulations. The skill flags these as "confirm current rules" and never invents numbers.
- Commencement is phased under amended s.1(3). Gazette 2498/16 appoints 1 January 2027 for ss.2–3 and Parts I and III. Verify applicable Orders as of the audit date.
- Code can show evidence for some criteria (C02, C03, C06–C10, C12–C15, C19, C22, C23); others (C11, C16, C18, C20, C21, C25, C26) depend on organisational facts and are reported as such.

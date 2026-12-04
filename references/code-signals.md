# Code & Config Signals

Use these to find personal data and compliance evidence quickly. Heuristic only; always read the surrounding code.

## Personal data field names (grep, case-insensitive)
Identity: `name`, `first_name`, `last_name`, `nic`, `national_id`, `passport`, `driving_licen`, `dob`, `birth`, `gender`, `age`
Contact: `email`, `phone`, `mobile`, `msisdn`, `address`, `postal`, `whatsapp`
Financial: `bank`, `account_no`, `iban`, `card`, `cvv`, `salary`, `income`, `tax`
Sensitive: `religion`, `ethnic`, `race`, `political`, `union`, `health`, `medical`, `diagnosis`, `disability`, `sexual`, `criminal`, `conviction`, `biometric`, `fingerprint`, `face`, `genetic`
Tech identifiers: `ip_address`, `device_id`, `idfa`, `gaid`, `imei`, `fcm_token`, `cookie`, `session`, `lat`, `lng`, `location`, `geo`
Children: `child`, `minor`, `guardian`, `parent`, `school`, `grade`

## Where to look
- `migrations/`, `schema.*`, `models/`, `entities/`, `prisma/schema.prisma`, `*.sql`, Firebase rules, Firestore collections, Supabase policies
- Forms/UI: signup, checkout, profile, KYC, onboarding, contact forms
- Network: API clients, `fetch`/`axios`/`http`/`dio` calls to non-first-party hosts
- SDKs (package.json, pubspec.yaml, Podfile, build.gradle, requirements.txt): Google Analytics/Firebase Analytics, Facebook/Meta SDK/Pixel, Mixpanel, Amplitude, Segment, Sentry, Crashlytics, AppsFlyer, Adjust, Hotjar, Clarity, Intercom, Zendesk, OneSignal, Twilio, SendGrid, Mailchimp, Stripe/PayHere, AdMob
- Infra: Dockerfile, terraform, serverless.yml, `.env*` (do not copy values), CI config, cloud regions
- Docs: README, `docs/`, privacy/terms pages, policies, runbooks

## Security red flags
- `md5(`, `sha1(` for passwords; plaintext password columns
- Hardcoded secrets/keys/tokens; `.env` committed
- `http://` endpoints, `verify=False`, `rejectUnauthorized: false`, `NODE_TLS_REJECT_UNAUTHORIZED=0`
- `console.log`/`print`/`logger` of user objects, request bodies, tokens
- Personal data in URLs/query strings
- Public S3/GCS buckets, `Access-Control-Allow-Origin: *` on authenticated APIs
- Open DB rules (`allow read, write: if true`)
- No auth/ownership checks on `/users/:id` style endpoints (IDOR)
- SQL built via string concatenation

## Compliance capability signals (presence = good evidence)
- Consent: tables/fields like `consent`, `opt_in`, `accepted_terms_at`, `privacy_version`, cookie banner library
- Rights: routes like `/export`, `/download-my-data`, `/delete-account`, `DELETE /users/me`, `unsubscribe`, `preferences`
- Retention: cron/TTL/scheduler, `purge`, `retention`, `expires_at`, lifecycle policies
- Security: `bcrypt`, `argon2`, `scrypt`, field encryption, KMS, RBAC/ACL, audit log tables
- Governance: `PRIVACY`, `DPIA`, `ROPA`, `incident`, `breach`, `DPO` files/sections

## Identity and regulator signals
- Identity/KYC/e-verification/OTP-as-a-service features, digital-ID integrations (candidates for the s.34 licence question, C25)
- Docs or code for regulator requests, audit trails, retrievable refusal and processing records (C26)
- Investigation, case-management, background-check or fraud-investigation features handling offence data (Schedule IV, C02/C04)

## Mobile specifics
- Android: `AndroidManifest.xml` permissions (location, contacts, camera, READ_PHONE_STATE), Data Safety consistency
- iOS: `Info.plist` usage strings, `PrivacyInfo.xcprivacy`, ATT usage
- Flutter/RN: analytics init at app start before consent; background location

## Web specifics
- Scripts loaded in `<head>` (GA, GTM, pixels) before consent; cookies set on first load; `localStorage` identifiers; cookie banner defaults

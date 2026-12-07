#!/usr/bin/env python3
"""Heuristic inventory scanner for the PDPA (Sri Lanka) compliance skill.

Language-agnostic text scan. It finds *candidates* (personal-data fields, third-party
trackers, security red flags, compliance-capability signals) so the auditor knows where
to read. It does NOT decide compliance. Standard library only. Read-only: never
modifies the project, never follows symlinks, never prints secret values or e-mail addresses, never makes
network calls.

Usage: python3 scan_pii.py <project-root> [--format markdown|json] [--max-hits N]
"""
import argparse, json, os, re, stat, sys
from collections import defaultdict

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".next", ".dart_tool", "Pods",
             "__pycache__", ".venv", "venv", "env", ".gradle", ".idea", "target", "coverage"}
TEXT_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".kt", ".kts", ".swift", ".m", ".h", ".dart",
            ".go", ".rb", ".php", ".cs", ".rs", ".scala", ".sql", ".prisma", ".graphql", ".gql", ".proto",
            ".json", ".yml", ".yaml", ".toml", ".xml", ".gradle", ".plist", ".html", ".htm", ".vue",
            ".svelte", ".md", ".txt", ".tf", ".env", ".ini", ".cfg", ".conf", ".properties", ".sh"}
MAX_BYTES = 1_000_000

PII = {
 "identity": r"\b(first_?name|last_?name|full_?name|nic|national_?id|passport|driving_?licen[cs]e|date_?of_?birth|dob|birth_?date|gender)\b",
 "contact": r"\b(e_?mail|phone|mobile|msisdn|whatsapp|address|postal_?code|zip_?code)\b",
 "financial": r"\b(bank_?account|account_?(no|number)|iban|card_?(no|number)|cvv|credit_?card|salary|income|credit_?score)\b",
 "special-category": r"\b(religion|ethnic\w*|race|political\w*|health|medical|diagnos\w+|disabilit\w+|sexual\w*|criminal|conviction\w*|biometric\w*|fingerprint|face_?(id|embedding|template)|genetic\w*|selfie)\b",
 "child": r"\b(child|children|minor|guardian|parental|under_?16|school|grade|kid|kids)\b",
 "online-id/location": r"\b(ip_?address|device_?id|idfa|gaid|imei|advertising_?id|fcm_?token|latitude|longitude|geo_?location|gps)\b",
}
TRACKERS = r"(google-analytics|googletagmanager|gtag\(|firebase_?analytics|firebase-analytics|crashlytics|sentry|mixpanel|amplitude|segment\.(com|io)|fbq\(|facebook\.net|connect\.facebook|meta_?pixel|appsflyer|adjust\.com|branch\.io|hotjar|clarity\.ms|intercom|zendesk|onesignal|admob|google_?mobile_?ads|mailchimp|sendgrid|twilio|stripe|payhere|datadog|logrocket|fullstory|heap\.io|tiktok.*pixel|linkedin.*insight)"
SECURITY = {
 "weak-password-hash": r"\b(md5|sha1)\s*\(|createHash\(['\"](md5|sha1)|hashlib\.(md5|sha1)|MessageDigest\.getInstance\(\"(MD5|SHA-?1)\"\)",
 "tls-disabled": r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['\"]?0|InsecureSkipVerify\s*:\s*true|badCertificateCallback",
 "plain-http-endpoint": r"[\"']http://(?!localhost|127\.0\.0\.1|0\.0\.0\.0|10\.|192\.168\.|schemas|www\.w3\.org|xmlns)[^\"'\s]+",
 "hardcoded-secret": r"(?i)(api[_-]?key|secret|passwd|password|token|private[_-]?key)\s*[:=]\s*[\"'][A-Za-z0-9_\-/+=]{12,}[\"']",
 "open-db-rules": r"allow\s+read\s*,\s*write\s*:\s*if\s+true|\"\.read\"\s*:\s*true|\"\.write\"\s*:\s*true",
 "cors-wildcard": r"Access-Control-Allow-Origin['\"]?\s*[:,]\s*['\"]?\*|origin\s*:\s*['\"]\*['\"]|cors\(\s*\)",
 "pii-in-logs": r"(?i)(console\.log|print|println|logger?\.(info|debug|warn|error)|Log\.[dviwe]|debugPrint|NSLog)\s*\(.*(email|phone|nic|password|token|address|user\b|req\.body)",
 "sql-string-concat": r"(?i)(select|insert|update|delete)\s.+(\+\s*\w+|\$\{|%s|f\")",
}
SIGNALS = {
 "consent": r"(?i)\b(consent|opt_?in|opt_?out|accepted_?terms|privacy_?(policy|version)|cookie_?(banner|consent)|gdpr|pdpa)\b",
 "export-access": r"(?i)(data[-_ ]?export|download[-_ ]?my[-_ ]?data|export[-_ ]?user|subject[-_ ]?access|/me/data)",
 "deletion": r"(?i)(delete[-_ ]?account|erase[-_ ]?user|delete[-_ ]?user|anonymi[sz]e|right[-_ ]?to[-_ ]?erasure|DELETE\s+/users?/(me|:id))",
 "retention": r"(?i)(retention|purge|ttl|expires?_?at|lifecycle|cleanup_?job|cron)",
 "security-controls": r"(?i)(bcrypt|argon2|scrypt|pbkdf2|aes-?(gcm|256)|kms|encrypt\w*|helmet|rbac|authorize|permission|mfa|two_?factor|totp)",
 "breach-governance": r"(?i)(breach|incident[-_ ]?response|dpia|ropa|data[-_ ]?protection[-_ ]?officer|\bdpo\b|processing[-_ ]?records)",
 "marketing": r"(?i)(unsubscribe|newsletter|sms[-_ ]?campaign|push[-_ ]?notification|marketing|promo(tion)?al)",
 "automated-decision": r"(?i)(credit[-_ ]?scor\w*|risk[-_ ]?scor\w*|auto[-_ ]?(approve|reject|decline)|fraud[-_ ]?score|recommend\w*|ml[-_ ]?model|predict\w*|profil(e|ing)_?score)",
}
GOV_FILES = re.compile(r"(?i)(privacy|terms|dpia|ropa|breach|incident|gdpr|pdpa|data[-_ ]?protection|retention)")

def iter_files(root):
    # Never follow symlinks (a link could point outside the project, e.g. to ~/.ssh)
    # and read only regular files (a FIFO or device would hang or misbehave).
    for d, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not os.path.islink(os.path.join(d, x))]
        for f in files:
            p = os.path.join(d, f)
            ext = os.path.splitext(f)[1].lower()
            if ext in TEXT_EXT or f.startswith(".env") or f in ("Dockerfile", "Makefile"):
                try:
                    st = os.lstat(p)
                except OSError:
                    continue
                if stat.S_ISREG(st.st_mode) and st.st_size <= MAX_BYTES:
                    yield p

SECRET_RX = re.compile(SECURITY["hardcoded-secret"])
# Values are hidden, never printed: secrets assigned to secret-looking keys (quoted or not),
# credentials inside URLs, long token-like strings, and e-mail addresses (personal data).
SECRET_KEY_VALUE = re.compile(r"(?i)\b([A-Za-z0-9_.-]*(key|secret|token|pass(word|wd)?|pwd|credential|auth|dsn|private|salt|cookie|session)[A-Za-z0-9_.-]*[\"']?\s*[:=]\s*)(\S+)")
URL_CREDS = re.compile(r"(://)[^/\s:@]+:[^/\s@]+@")
LONG_TOKEN = re.compile(r"(?=[A-Za-z0-9_\-+/=]*\d)(?=[A-Za-z0-9_\-+/=]*[A-Za-z])[A-Za-z0-9_\-+/=]{24,}")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")

def redact(line, env_file=False):
    line = line.strip()
    if env_file and "=" in line and not line.startswith("#"):
        return line.split("=", 1)[0] + "=<redacted>"  # .env files: key names only
    if SECRET_RX.search(line):
        line = re.sub(r"([\"'])[A-Za-z0-9_\-/+=]{12,}\1", r"\1<redacted>\1", line)
    line = URL_CREDS.sub(r"\1<redacted>@", line)
    line = SECRET_KEY_VALUE.sub(lambda m: m.group(1) + "<redacted>", line)
    line = EMAIL.sub("<email>", line)
    line = LONG_TOKEN.sub("<redacted>", line)
    return line[:160]

def scan(root, max_hits):
    res = {"pii": defaultdict(list), "trackers": [], "security": defaultdict(list),
           "signals": defaultdict(list), "governance_files": [], "stats": {"files": 0}}
    comp = {
        "pii": {k: re.compile(v, re.I) for k, v in PII.items()},
        "sec": {k: re.compile(v) for k, v in SECURITY.items()},
        "sig": {k: re.compile(v) for k, v in SIGNALS.items()},
        "trk": re.compile(TRACKERS, re.I),
    }
    for p in iter_files(root):
        rel = os.path.relpath(p, root)
        res["stats"]["files"] += 1
        if GOV_FILES.search(os.path.basename(p)):
            res["governance_files"].append(rel)
        env = os.path.basename(p).startswith(".env")
        try:
            with open(p, "r", encoding="utf-8", errors="ignore") as fh:
                for n, line in enumerate(fh, 1):
                    if len(line) > 2000:
                        continue
                    for k, rx in comp["pii"].items():
                        if rx.search(line) and len(res["pii"][k]) < max_hits:
                            res["pii"][k].append(f"{rel}:{n}: {redact(line, env)}")
                    m = comp["trk"].search(line)
                    if m and len(res["trackers"]) < max_hits * 2:
                        res["trackers"].append(f"{rel}:{n}: {m.group(0)}")
                    for k, rx in comp["sec"].items():
                        if rx.search(line) and len(res["security"][k]) < max_hits:
                            res["security"][k].append(f"{rel}:{n}: {redact(line, env)}")
                    for k, rx in comp["sig"].items():
                        if rx.search(line) and len(res["signals"][k]) < max_hits:
                            res["signals"][k].append(f"{rel}:{n}: {redact(line, env)}")
        except OSError:
            continue
    return res

def to_markdown(res):
    out = [f"# PDPA heuristic scan\n\nFiles scanned: {res['stats']['files']}. Candidates only; read the code before judging.\n"]
    def section(title, mapping):
        out.append(f"## {title}\n")
        if not mapping:
            out.append("_none found_\n")
        for k, hits in mapping.items():
            out.append(f"### {k} ({len(hits)}{'+' if len(hits) else ''})")
            out.extend(f"- `{h}`" for h in hits)
            out.append("")
    section("Personal-data field candidates", res["pii"])
    out.append("## Third-party trackers / SDKs (possible processors, cross-border flows, consent gating)\n")
    out += [f"- `{h}`" for h in res["trackers"]] or ["_none found_"]
    out.append("")
    section("Security red flags (s.10)", res["security"])
    section("Compliance-capability signals (evidence of controls)", res["signals"])
    out.append("## Governance / policy files present\n")
    out += [f"- `{f}`" for f in res["governance_files"]] or ["_none found: no privacy/DPIA/breach/retention docs by filename_"]
    return "\n".join(out)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root")
    ap.add_argument("--format", choices=["markdown", "json"], default="markdown")
    ap.add_argument("--max-hits", type=int, default=15, help="max hits per category")
    a = ap.parse_args()
    if not os.path.isdir(a.root):
        sys.exit(f"not a directory: {a.root}")
    res = scan(a.root, a.max_hits)
    print(json.dumps(res, indent=2, default=list) if a.format == "json" else to_markdown(res))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Static regression checks for SRI-WEB-001; not browser or accessibility QA."""
from pathlib import Path
import sys

SOURCE = Path("products/concrete/SRI-WEB-001-local-business-website-builder.html")

def main() -> int:
    if not SOURCE.is_file():
        print(f"FAIL: source file missing: {SOURCE}")
        return 1
    html = SOURCE.read_text(encoding="utf-8")
    checks = {
        "user-provided text is HTML-escaped": 'const esc=s=>String(s||"").replace(/[&<>"\']/g,c=>' in html,
        "WhatsApp number is limited to 10–15 digits": r"/^\d{10,15}$/" in html,
        "empty services have a useful fallback": "अभी सेवाएँ नहीं जोड़ी गई हैं। कृपया विवरण के लिए व्यवसाय से संपर्क करें।" in html,
        "empty services without contact details do not direct users to unavailable contact": "अभी सेवाएँ नहीं जोड़ी गई हैं। व्यवसाय की सेवाएँ और संपर्क विवरण जोड़ें।" in html,
        "new-tab WhatsApp link uses noopener and noreferrer": 'target="_blank" rel="noopener noreferrer"' in html,
        "download object URL is revoked after a delay": "setTimeout(()=>URL.revokeObjectURL(url),1000)" in html,
        "generated contact guidance does not promise unavailable follow-up": "हम आपसे संपर्क करेंगे" not in html and "const contactIntro=wa?" in html,
        "builder does not prefill invented business claims or services": '<input id="biz" value=""' in html and '<textarea id="about" placeholder=' in html and '<textarea id="services" placeholder=' in html,
        "download and copy require a business name": 'if(!data().biz){el("status").textContent="पहले व्यवसाय का नाम भरें;' in html and 'खाली नाम वाला कोड कॉपी नहीं होगा।' in html,
    }
    for label, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {label}")
    failures = sum(not passed for passed in checks.values())
    print(f"Static regression summary: {len(checks)-failures}/{len(checks)} passed.")
    print("This script checks source patterns only; it does not execute the page or verify browser behavior.")
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main())

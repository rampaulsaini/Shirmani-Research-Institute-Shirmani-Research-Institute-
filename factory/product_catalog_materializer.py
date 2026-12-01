#!/usr/bin/env python3
"""Materialize only offers that pass the autonomous commercial admission gate."""
from pathlib import Path
import html
import json

from catalog_admission import admitted_public_offers

ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT / "factory/product-catalog.json").read_text(encoding="utf-8"))
out = ROOT / "generated"
out.mkdir(exist_ok=True)

# Fail closed: missing evidence, manual payment, manual dispatch, or a missing
# checkout/delivery route keeps an offer out of the public machine-readable feed.
offers = admitted_public_offers(catalog)
public = {
    "schema_version": 2,
    "mode": "AUTONOMOUS_COMMERCIAL_CATALOG",
    "principle": (
        "Only owner-approved offers with buyer, deliverable, QC, rights, privacy, "
        "cost, checkout, delivery, support, and release evidence are public."
    ),
    "offer_count": len(offers),
    "admission_status": "APPROVED_OFFERS_AVAILABLE" if offers else "NO_APPROVED_AUTONOMOUS_OFFERS",
    "offers": offers,
}
(out / "product-catalog-public.json").write_text(
    json.dumps(public, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)

cards = []
for offer in offers:
    name = html.escape(offer["name"])
    lane = html.escape(str(offer.get("lane", "Digital Product")))
    description = html.escape(str(offer.get("description", "")))
    delivery = html.escape(offer["delivery"])
    price = f"₹{int(offer['price_inr']):,}"
    product_route = html.escape(offer["delivery_route"], quote=True)
    checkout_url = html.escape(offer["checkout_url"], quote=True)
    cards.append(
        f'<article class="card"><div class="tag">{lane}</div>'
        f'<h2>{name}</h2><p>{description}</p><div class="price">{price}</div>'
        f'<p>Delivery: <b>{delivery}</b> · <span class="status">Autonomous release approved</span></p>'
        f'<div class="actions"><a class="btn" href="{product_route}">Product details</a>'
        f'<a class="btn buy" href="{checkout_url}" target="_blank" rel="noopener noreferrer">Secure checkout</a></div></article>'
    )

if cards:
    catalogue_content = '<div class="grid">' + "".join(cards) + "</div>"
else:
    catalogue_content = """
    <section class="empty" aria-live="polite">
      <h2>अभी कोई उत्पाद स्वचालित बिक्री के लिए प्रमाणित नहीं है</h2>
      <p>अधूरे, परीक्षणाधीन, निःशुल्क demo और manual-dispatch candidates इस सार्वजनिक बिक्री सूची में नहीं दिखाए जाते।</p>
      <p>हर सूची को वास्तविक खरीदार की जरूरत, कार्यशील deliverable, गुणवत्ता, अधिकार, गोपनीयता, लागत, सुरक्षित checkout और स्वचालित delivery के प्रमाण के बाद ही प्रकाशित किया जाएगा।</p>
      <a class="btn" href="writing-research-enquiry.html">केवल scope review के लिए enquiry</a>
      <p class="note">यह enquiry ऑर्डर या भुगतान नहीं बनाती। अंतिम सेवा, scope, मूल्य और delivery की पुष्टि अलग से आवश्यक है।</p>
    </section>
    """

page = f'''<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SHIRMANI — Approved Digital Products & Services</title>
<meta name="description" content="Only evidence-approved digital products, tools, and AI services from Shirmani Research Institute.">
<style>
:root{{color-scheme:dark}}
*{{box-sizing:border-box}}
body{{margin:0;background:#080b11;color:#eef2f7;font-family:system-ui,sans-serif;line-height:1.6}}
main{{max-width:1120px;margin:auto;padding:24px 16px 70px}}
h1,h2{{color:#d4af37}}
.hero,.card,.empty{{background:#111827;border:1px solid #334155;border-radius:16px;padding:20px}}
.hero{{margin-bottom:18px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
.tag{{display:inline-block;border:1px solid #475569;border-radius:999px;padding:4px 8px;color:#67e8f9;font-size:.76rem}}
.price{{font-size:1.35rem;font-weight:800;color:#f5d76e;margin:8px 0}}
.status{{color:#6ee7b7;font-weight:700;font-size:.88rem}}
.actions{{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}}
.btn{{display:inline-block;background:#d4af37;color:#111;padding:10px 14px;border-radius:10px;text-decoration:none;font-weight:800}}
.buy{{background:#6ee7b7}}
.muted,.note{{color:#aeb8c8}}
.empty{{margin-top:16px}}
.note{{border-left:4px solid #67e8f9;padding:10px 12px;background:#101d2b}}
footer{{margin-top:24px;color:#aeb8c8}}
</style>
</head>
<body><main>
<section class="hero">
  <h1>SHIRMANI · प्रमाणित डिजिटल उत्पाद और सेवाएँ</h1>
  <p><strong>{len(offers)} approved autonomous offers</strong></p>
  <p class="muted">यह सूची केवल उन उत्पादों को दिखाती है जिनके buyer-need, deliverable, quality, rights, privacy, cost, secure checkout और automated delivery प्रमाण स्वीकृत हैं।</p>
  <p><a href="index.html">मुख्य प्रवेश</a> · <a href="generated/product-catalog-public.json">सार्वजनिक machine-readable सूची</a></p>
</section>
{catalogue_content}
<section class="empty" style="margin-top:18px">
  <h2>प्रकाशन का नियम</h2>
  <p>किसी नाम, prototype, generated page, workflow run, enquiry या quote को बिक्री/आय नहीं माना जाता। सार्वजनिक listing के लिए वास्तविक buyer workflow, tested output, स्पष्ट मूल्य, लागत, सुरक्षित payment और प्रमाणित delivery आवश्यक हैं।</p>
</section>
<footer>SHIRMANI Research Institute · Evidence-first catalogue · Enquiry is not an order or payment.</footer>
</main></body></html>
'''
(ROOT / "products.html").write_text(page, encoding="utf-8")

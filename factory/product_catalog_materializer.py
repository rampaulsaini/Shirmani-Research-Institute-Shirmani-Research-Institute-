#!/usr/bin/env python3
from pathlib import Path
import json
import html

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "factory/product-catalog.json"
OUT = ROOT / "generated"
OUT.mkdir(exist_ok=True)

catalog = json.loads(SOURCE.read_text(encoding="utf-8"))
offers = [
    offer | {"lane": lane["id"], "priority": lane["priority"]}
    for lane in catalog.get("lanes", [])
    for offer in lane.get("offers", [])
    if offer.get("public_visibility") == "PUBLIC_PILOT_ENQUIRY"
    and offer.get("commercial_status") == "PILOT_ENQUIRY_ONLY"
    and offer.get("asset_evidence") == "PUBLIC_OFFER_PAGE_IN_MAIN_SOURCE"
    and offer.get("offer_page")
]
public = {
    "schema_version": 2,
    "mode": "INCOME_FIRST_PILOT_CATALOG",
    "principle": "A pilot enquiry is not an accepted order or completed sale. Price and scope require written agreement.",
    "offer_count": len(offers),
    "offers": offers,
}
(OUT / "product-catalog-public.json").write_text(
    json.dumps(public, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)

def esc(value):
    return html.escape(str(value or ""), quote=True)

cards = []
for offer in offers:
    scope = offer.get("scope", {})
    languages = " / ".join(scope.get("languages", []))
    price = offer.get("price_inr")
    price_text = f"₹{int(price):,} · {offer.get('price_note', 'proposed')}" if price else "Quote required"
    summary = offer.get("description", "")
    details = (
        f"Up to {scope.get('max_words', 0)} words; {languages}; "
        f"{scope.get('revisions', 0)} consolidated revision(s); "
        f"{scope.get('delivery_target', 'timeline to be agreed')}."
    )
    cards.append(
        '<article class="card">'
        '<div class="tag">PILOT ENQUIRY · NOT AN ACCEPTED ORDER</div>'
        f'<h2>{esc(offer.get("name"))}</h2>'
        f'<div class="price">{esc(price_text)}</div>'
        f'<p>{esc(summary)}</p><p>{esc(details)}</p>'
        '<p class="status">Final scope, price and delivery date require written agreement. '
        'Payment and revenue are not claimed by this listing.</p>'
        f'<a class="btn" href="{esc(offer.get("offer_page"))}">Open pilot offer and enquiry</a>'
        '</article>'
    )

cards_html = "".join(cards) or '<p class="empty">No offer has passed the publication gate.</p>'
page = f'''<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SHIRMANI — Income-First Pilot Offer</title>
<meta name="description" content="One clearly scoped Hindi/English writing and editing pilot enquiry.">
<style>
body{{margin:0;background:#080b11;color:#eef2f7;font:16px/1.6 system-ui,sans-serif}}
main{{max-width:900px;margin:auto;padding:24px 16px 70px}}
h1,h2{{color:#d4af37}}.hero,.card,.rule{{background:#111827;border:1px solid #334155;border-radius:16px;padding:20px;margin:14px 0}}
.tag{{color:#67e8f9;font-weight:800;font-size:.78rem}}.price{{font-size:1.4rem;font-weight:900;color:#f5d76e;margin:8px 0}}
.status,.muted{{color:#aeb8c8}}.btn{{display:inline-block;background:#d4af37;color:#111;padding:10px 14px;border-radius:10px;text-decoration:none;font-weight:800}}
.empty{{padding:24px;color:#aeb8c8}}a{{color:#67e8f9}}
</style></head><body><main>
<section class="hero"><h1>SHIRMANI — Income-First Pilot</h1>
<p><strong>{len(offers)} public pilot enquiry offer(s)</strong></p>
<p class="muted">Only the currently scoped pilot enquiry is listed. Other catalogue candidates, unverified external products and free prototypes are not presented as sale-ready offers.</p>
<p><a href="index.html">Main Hub</a> · <a href="first-paid-pilot-offer.html">Pilot offer and enquiry</a></p></section>
{cards_html}
<section class="rule"><h2>Truth and payment gate</h2>
<p>Enquiry is not an order. Final deliverables, price, deadline, revisions and payment terms must be confirmed in writing before work starts. No automated dispatch, sale, payment or income is claimed.</p></section>
</main></body></html>
'''
(ROOT / "products.html").write_text(page, encoding="utf-8")

#!/usr/bin/env python3
"""Build an honest public dashboard for browser-demo assets; never imply commercial approval."""
from __future__ import annotations
import html
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "generated"
catalog = json.loads((GEN / "1000-digital-products.json").read_text(encoding="utf-8"))
products = catalog.get("products", [])
families = catalog.get("family_definitions", [])

def esc(value: object) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)

demo_assets = sum(
    1 for p in products
    if p.get("status") == "BROWSER_DEMO_ASSET"
    and (ROOT / str(p.get("asset", ""))).is_file()
)
commercial_approved = sum(
    1 for p in products
    if p.get("commercial_status") == "APPROVED"
    and p.get("price_approval_state") == "APPROVED"
)
cards = []
for p in products:
    asset = str(p.get("asset", ""))
    cards.append(
        '<article class="card">'
        f'<span class="tag">{esc(p.get("category"))}</span>'
        f'<h3>{esc(p.get("name"))}</h3>'
        f'<p><b>{esc(p.get("id"))}</b> · {esc(p.get("engine"))}</p>'
        '<p class="status">BROWSER DEMO ONLY · NOT APPROVED FOR SALE</p>'
        f'<p>{esc(p.get("description"))}</p>'
        f'<p>QC <b>{esc(p.get("qc_code"))}</b> · Gate <b>{esc(p.get("gate_no"))}</b> · Dispatch <b>{esc(p.get("dispatch_no"))}</b></p>'
        '<p>Price, discount, guarantee, packing and customer delivery: NOT APPROVED / NOT AVAILABLE.</p>'
        f'<a href="{esc(asset)}">Open demo</a> '
        f'<a href="products/production-launch-center.html?id={esc(p.get("id"))}">Demo centre</a>'
        '</article>'
    )

stamp = datetime.now(timezone.utc).isoformat()
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SHIRMANI — Browser Demo Catalogue</title>
<style>
body{{margin:0;background:#061018;color:#eef5f8;font:16px/1.5 system-ui}}main{{max-width:1400px;margin:auto;padding:22px 14px 80px}}
h1,h2,h3{{color:#ffd84a}}.hero,.stat,.card{{background:#101923;border:1px solid #354858;border-radius:18px;padding:16px;margin:12px 0}}
.hero{{border:2px solid #ffd84a}}.stats,.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}
.num{{font-size:2rem;font-weight:900}}.tag{{display:inline-block;border:1px solid #5ee7ff;border-radius:99px;padding:3px 9px;color:#5ee7ff;font-size:.75rem}}
.status{{font-weight:900;color:#f6c453}}a{{display:inline-block;background:#ffd84a;color:#101010;text-decoration:none;padding:9px 12px;border-radius:8px;font-weight:800}}
input{{width:100%;box-sizing:border-box;padding:12px;background:#081019;color:#fff;border:1px solid #405466;border-radius:8px}}
</style></head><body><main>
<section class="hero"><span class="tag">CATALOGUE · BROWSER DEMOS · COMMERCIAL GATE CLOSED</span>
<h1>SHIRMANI Browser Demo Catalogue</h1>
<p>Catalogue identities and demo pages are not independent customer-ready products. No price, discount, guarantee, sale, payment or delivery is approved by this dashboard.</p>
<p>Updated {esc(stamp)}</p><a href="products/production-launch-center.html">Open Demo Centre</a></section>
<section class="stats">
<div class="stat"><b>Catalogue identities</b><div class="num">{len(products):,}</div></div>
<div class="stat"><b>Existing browser demo files</b><div class="num">{demo_assets:,}</div></div>
<div class="stat"><b>Commercially approved offers</b><div class="num">{commercial_approved:,}</div></div>
<div class="stat"><b>Dispatch released</b><div class="num">0</div></div>
<div class="stat"><b>Catalogue families</b><div class="num">{len(families)}</div></div>
</section>
<section><h2>Catalogue families</h2><div class="grid">
{''.join(f'<div class="card"><b>{esc(x.get("label"))}</b><br>Commercial price: NOT APPROVED</div>' for x in families)}
</div></section>
<section><h2>Demo catalogue</h2><input id="q" placeholder="Search product, category or engine…">
<div id="grid" class="grid">{''.join(cards)}</div></section>
</main><script>
const q=document.getElementById('q'),all=[...document.getElementById('grid').children];
q.oninput=()=>{{const s=q.value.toLowerCase();all.forEach(x=>x.style.display=x.textContent.toLowerCase().includes(s)?'block':'none')}};
</script></body></html>'''
(ROOT / "production-dashboard.html").write_text(page, encoding="utf-8")

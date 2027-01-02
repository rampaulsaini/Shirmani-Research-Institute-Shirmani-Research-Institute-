#!/usr/bin/env python3
"""Deterministic QC gate for products that have actually been produced."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; GEN=ROOT/"generated"
catalog=json.loads((GEN/"1000-digital-products.json").read_text(encoding="utf-8"))
overlay=json.loads((GEN/"concrete-production-overlay.json").read_text(encoding="utf-8")) if (GEN/"concrete-production-overlay.json").exists() else {"products":[]}
produced={p.get("id"):p for p in overlay.get("products",[]) if p.get("production_state")=="PRODUCED"}
products=[p for p in catalog.get("products",[]) if p.get("id") in produced]; errors=[]; passed=0
required=["id","name","category","engine","asset","qc_code","gate_no","dispatch_no","qr_payload","description"]
for p in products:
    missing=[k for k in required if k not in p or p[k] in ("",None)]; asset=ROOT/p.get("asset",""); qr=str(p.get("qr_payload",""))
    tokens=[f"QC:{p.get('qc_code')}",f"GATE:{p.get('gate_no')}","DISPATCH:NO"]
    if missing: errors.append({"id":p.get("id"),"error":"missing_fields","fields":missing})
    if not asset.is_file(): errors.append({"id":p.get("id"),"error":"missing_asset","asset":p.get("asset")})
    for token in tokens:
        if token not in qr: errors.append({"id":p.get("id"),"error":"qr_missing","token":token})
    price_free = "PRICE:" not in qr
    if not price_free: errors.append({"id":p.get("id"),"error":"unapproved_price_in_qr_payload"})
    if not missing and asset.is_file() and price_free and all(t in qr for t in tokens): passed+=1
ids={e["id"] for e in errors}
payload={"generated_at":datetime.now(timezone.utc).isoformat(),"gate":"PRODUCT-QC-GATE","scope":"PRODUCED_PRODUCTS_ONLY","catalog_count":len(catalog.get("products",[])),"produced_count":len(products),"qc_passed":passed,"qc_failed":len(ids),"pass_percent":round(passed/len(products)*100,2) if products else 0,"dispatch_default":"NO","release_state":"QC_PASS_READY_FOR_DISPATCH" if not errors else "QC_REVIEW_REQUIRED","checks":["catalog identity fields","browser demo asset exists","QR QC code","Gate No.","Dispatch No.","description","QR excludes unapproved commercial price"],"commercial_state":"NOT_APPROVED","dispatch_authorized":False,"integrity":{"deterministic_qc":True,"commercial_approval":False,"independent_scientific_verification":False,"sale_claim":False},"errors":errors[:500]}
(GEN/"product-qc-gate.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
import sys
sys.path.insert(0, str(ROOT))
from factory.qc_state_contract import sync_public_qc_state
sync_public_qc_state(ROOT, len(catalog.get("products", [])))
print(json.dumps(payload,ensure_ascii=False))
if errors: raise SystemExit(1)

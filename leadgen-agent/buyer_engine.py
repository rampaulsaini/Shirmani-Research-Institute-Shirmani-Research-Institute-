#!/usr/bin/env python3
"""SRI existing-buyer matching engine. Public evidence in; proposal drafts out. Never sends."""
from __future__ import annotations
import argparse, csv, json, os, re, sqlite3
from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
DB = Path(os.getenv("SRI_BUYER_DB", str(ROOT / "data" / "buyer_engine.sqlite3")))
USAGE_TYPES = {"OFFICIAL_CUSTOMER_CASE", "OFFICIAL_CUSTOMER_STATEMENT", "PUBLIC_SYSTEM_USE"}
PURCHASE_TYPES = {"PUBLIC_CONTRACT_AWARD", "OFFICIAL_PURCHASE_DISCLOSURE", "PAID_SUBSCRIPTION_CASE"}
CONTACT_BASES = {"OFFICIAL_WEBSITE_CONTACT_PAGE", "OFFICIAL_BUSINESS_EMAIL", "OFFICIAL_PROCUREMENT_PORTAL"}

def clean(v): return (v or "").strip()
def truth(v): return clean(v).lower() in {"1","true","yes","approved"}
def valid_https(v):
    try:
        p=urlparse(clean(v)); return p.scheme=="https" and bool(p.netloc)
    except ValueError: return False
def norm(v): return re.sub(r"[^a-z0-9]+"," ",clean(v).lower()).strip()
def parse_date(v):
    try: return date.fromisoformat(clean(v))
    except ValueError: return None
def fresh(v, days=730):
    d=parse_date(v)
    return bool(d and 0 <= (date.today()-d).days <= days)

def connect():
    DB.parent.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; c.execute("PRAGMA foreign_keys=ON"); return c

def init():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS products(
          product_id TEXT PRIMARY KEY, title TEXT NOT NULL, category TEXT NOT NULL, use_case_key TEXT NOT NULL,
          problem_solved TEXT NOT NULL, release_status TEXT NOT NULL,
          owner_approved INTEGER NOT NULL DEFAULT 0, price_inr TEXT NOT NULL DEFAULT '',
          proof_url TEXT NOT NULL DEFAULT '', test_report_url TEXT NOT NULL DEFAULT '',
          delivery_manifest_url TEXT NOT NULL DEFAULT '', delivery_sla TEXT NOT NULL DEFAULT '',
          limits TEXT NOT NULL DEFAULT '', support_terms TEXT NOT NULL DEFAULT '',
          revision_policy TEXT NOT NULL DEFAULT '', updated_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS buyers(
          buyer_id TEXT PRIMARY KEY, org_name TEXT NOT NULL, website TEXT NOT NULL,
          country TEXT NOT NULL DEFAULT '', category TEXT NOT NULL, use_case_key TEXT NOT NULL,
          comparable_product TEXT NOT NULL, usage_evidence_type TEXT NOT NULL,
          usage_source_url TEXT NOT NULL, usage_date TEXT NOT NULL,
          purchase_evidence_type TEXT NOT NULL, purchase_source_url TEXT NOT NULL,
          purchase_date TEXT NOT NULL, official_contact_url TEXT NOT NULL,
          contact_basis TEXT NOT NULL, opt_out INTEGER NOT NULL DEFAULT 0,
          updated_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS matches(
          product_id TEXT NOT NULL REFERENCES products(product_id),
          buyer_id TEXT NOT NULL REFERENCES buyers(buyer_id), score INTEGER NOT NULL,
          status TEXT NOT NULL, reasons TEXT NOT NULL, checked_at TEXT NOT NULL,
          PRIMARY KEY(product_id,buyer_id));
        CREATE TABLE IF NOT EXISTS proposal_drafts(
          draft_id INTEGER PRIMARY KEY AUTOINCREMENT, product_id TEXT NOT NULL,
          buyer_id TEXT NOT NULL, subject TEXT NOT NULL, body TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'DRAFT_ONLY', created_at TEXT NOT NULL,
          FOREIGN KEY(product_id,buyer_id) REFERENCES matches(product_id,buyer_id));
        """)
    return str(DB)

def import_csv(path, table):
    init(); count=0
    with open(path,newline="",encoding="utf-8-sig") as f, connect() as c:
        for raw in csv.DictReader(f):
            r={k:clean(v) for k,v in raw.items() if k}
            if table=="products":
                pid=r.get("product_id","")
                if not pid or not r.get("title") or not r.get("category") or not r.get("use_case_key"): continue
                fields=("product_id","title","category","use_case_key","problem_solved","release_status","owner_approved","price_inr","proof_url","test_report_url","delivery_manifest_url","delivery_sla","limits","support_terms","revision_policy")
                vals=[pid,r.get("title",""),r.get("category",""),r.get("use_case_key",""),r.get("problem_solved",""),r.get("release_status","NOT_READY"),int(truth(r.get("owner_approved_to_offer"))),r.get("price_inr",""),r.get("proof_url",""),r.get("test_report_url",""),r.get("delivery_manifest_url",""),r.get("delivery_sla",""),r.get("limits",""),r.get("support_terms",""),r.get("revision_policy","")]
            else:
                bid=r.get("buyer_id","")
                if not bid or not r.get("org_name") or not r.get("category") or not r.get("use_case_key"): continue
                fields=("buyer_id","org_name","website","country","category","use_case_key","comparable_product","usage_evidence_type","usage_source_url","usage_date","purchase_evidence_type","purchase_source_url","purchase_date","official_contact_url","contact_basis","opt_out")
                vals=[bid,r.get("org_name",""),r.get("website",""),r.get("country",""),r.get("category",""),r.get("use_case_key",""),r.get("comparable_product",""),r.get("usage_evidence_type",""),r.get("usage_source_url",""),r.get("usage_date",""),r.get("purchase_evidence_type",""),r.get("purchase_source_url",""),r.get("purchase_date",""),r.get("official_contact_url",""),r.get("contact_basis",""),int(truth(r.get("opt_out")))]
            names=",".join(fields); marks=",".join("?" for _ in fields)
            updates=",".join(f"{x}=excluded.{x}" for x in fields[1:])
            c.execute(f"INSERT INTO {table}({names},updated_at) VALUES({marks},?) ON CONFLICT({fields[0]}) DO UPDATE SET {updates},updated_at=excluded.updated_at",vals+[datetime.now(timezone.utc).isoformat()])
            count+=1
    return count

def product_ready(p):
    try: positive_price=Decimal(clean(p["price_inr"]).replace(",","")) > 0
    except (InvalidOperation, ValueError): positive_price=False
    required=("problem_solved","price_inr","proof_url","test_report_url","delivery_manifest_url","delivery_sla","limits","support_terms","revision_policy")
    return (p["release_status"]=="READY_FOR_SALE" and p["owner_approved"]==1
            and positive_price and all(clean(p[k]) for k in required)
            and all(valid_https(p[k]) for k in ("proof_url","test_report_url","delivery_manifest_url")))

def evaluate(p,b):
    reasons=[]; score=0
    if norm(p["category"])==norm(b["category"]) and norm(p["use_case_key"])==norm(b["use_case_key"]): score+=20; reasons.append("category and use-case exact match")
    if b["usage_evidence_type"] in USAGE_TYPES and valid_https(b["usage_source_url"]) and fresh(b["usage_date"]): score+=25; reasons.append("recent official usage evidence")
    if b["purchase_evidence_type"] in PURCHASE_TYPES and valid_https(b["purchase_source_url"]) and fresh(b["purchase_date"]): score+=35; reasons.append("recent explicit purchase/contract evidence")
    if (valid_https(b["official_contact_url"]) and b["contact_basis"] in CONTACT_BASES
        and valid_https(b["website"]) and clean(b["comparable_product"])
        and b["usage_source_url"] != b["purchase_source_url"]): score+=10; reasons.append("official contact, organisation site, comparable product and separate evidence sources recorded")
    if not b["opt_out"]: score+=10; reasons.append("not opted out")
    else: reasons.append("opt-out: suppressed")
    ready=product_ready(p)
    qualified=(ready and score==100 and not b["opt_out"])
    if not ready: reasons.append("product release gate blocked")
    return score, ("QUALIFIED_EXISTING_BUYER" if qualified else "RESEARCH_ONLY"), reasons

def match_all():
    init(); out=[]
    with connect() as c:
        ps=c.execute("SELECT * FROM products").fetchall(); bs=c.execute("SELECT * FROM buyers").fetchall()
        for p in ps:
            for b in bs:
                if norm(p["category"])!=norm(b["category"]) or norm(p["use_case_key"])!=norm(b["use_case_key"]): continue
                score,status,reasons=evaluate(p,b)
                c.execute("""INSERT INTO matches VALUES(?,?,?,?,?,?)
                  ON CONFLICT(product_id,buyer_id) DO UPDATE SET score=excluded.score,status=excluded.status,reasons=excluded.reasons,checked_at=excluded.checked_at""",
                  (p["product_id"],b["buyer_id"],score,status,json.dumps(reasons),datetime.now(timezone.utc).isoformat()))
                out.append({"product_id":p["product_id"],"buyer_id":b["buyer_id"],"score":score,"status":status,"reasons":reasons})
    return out

def draft(product_id,buyer_id):
    init()
    with connect() as c:
        row=c.execute("""SELECT p.*,b.org_name,b.comparable_product,b.usage_source_url,b.purchase_source_url,b.official_contact_url,b.contact_basis,b.opt_out,m.status,m.score
          FROM products p JOIN matches m ON m.product_id=p.product_id JOIN buyers b ON b.buyer_id=m.buyer_id
          WHERE p.product_id=? AND b.buyer_id=?""",(product_id,buyer_id)).fetchone()
        if not row: raise ValueError("No recorded product/buyer match. Run match first.")
        if row["status"]!="QUALIFIED_EXISTING_BUYER" or row["opt_out"] or not product_ready(row):
            raise ValueError("Proposal blocked: product and buyer evidence gates are not both satisfied.")
        subject=f"{row['title']} — scoped alternative for {row['org_name']}"
        body=(f"Hello {row['org_name']} team,\n\n"
          f"We noticed public information indicating use of {row['comparable_product']}. "
          f"Usage source: {row['usage_source_url']}\n"
          f"Public purchase/contract source: {row['purchase_source_url']}\n\n"
          f"Shirmani Research Institute can offer {row['title']}: {row['problem_solved']}. "
          f"Price: INR {row['price_inr']}. Delivery: {row['delivery_sla']}. "
          f"Included limits: {row['limits']}. Support: {row['support_terms']}. "
          f"Revision policy: {row['revision_policy']}.\n\n"
          f"Product proof: {row['proof_url']}\nTest report: {row['test_report_url']}\n"
          f"Delivery manifest: {row['delivery_manifest_url']}\n\n"
          "If this is relevant, we would welcome permission to discuss fit and requirements. "
          "This is a draft for human review only; no message has been sent.")
        cur=c.execute("INSERT INTO proposal_drafts(product_id,buyer_id,subject,body,created_at) VALUES(?,?,?,?,?)",
          (product_id,buyer_id,subject,body,datetime.now(timezone.utc).isoformat()))
        return {"draft_id":cur.lastrowid,"status":"DRAFT_ONLY","recipient_route":row["official_contact_url"],"subject":subject,"body":body,"sender_invoked":False}

def main():
    ap=argparse.ArgumentParser(description="SRI evidence-first existing-buyer engine (no sending)")
    sp=ap.add_subparsers(dest="cmd",required=True)
    sp.add_parser("init")
    for name in ("import-products","import-buyers"):
        x=sp.add_parser(name); x.add_argument("csv_file")
    sp.add_parser("match")
    d=sp.add_parser("draft"); d.add_argument("product_id"); d.add_argument("buyer_id")
    a=ap.parse_args()
    if a.cmd=="init": result={"database":init()}
    elif a.cmd=="import-products": result={"imported":import_csv(a.csv_file,"products")}
    elif a.cmd=="import-buyers": result={"imported":import_csv(a.csv_file,"buyers")}
    elif a.cmd=="match": result=match_all()
    else: result=draft(a.product_id,a.buyer_id)
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__": main()

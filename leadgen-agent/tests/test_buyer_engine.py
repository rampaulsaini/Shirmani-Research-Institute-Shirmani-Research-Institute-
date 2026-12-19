import tempfile, unittest
from datetime import date, timedelta
from pathlib import Path
import buyer_engine as e

class BuyerEngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        e.DB=Path(self.tmp.name)/"test.sqlite3"
        e.init()
        with e.connect() as c:
            c.execute("""INSERT INTO products VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(
              "P1","SRI Ledger","Accounting","invoice_follow_up","Invoice follow-up tracker","READY_FOR_SALE",1,"999",
              "https://sri.example/product","https://sri.example/tests","https://sri.example/delivery",
              "2 days","Not statutory accounting","Email support","1 revision","now"))
            c.execute("""INSERT INTO buyers VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(
              "B1","Acme Ltd","https://acme.example","IN","Accounting","invoice_follow_up","Comparable SaaS",
              "OFFICIAL_CUSTOMER_CASE","https://acme.example/case",date.today().isoformat(),
              "PUBLIC_CONTRACT_AWARD","https://procurement.example/award",date.today().isoformat(),
              "https://acme.example/contact","OFFICIAL_WEBSITE_CONTACT_PAGE",0,"now"))
    def tearDown(self): self.tmp.cleanup()
    def test_paired_recent_evidence_qualifies(self):
        with e.connect() as c: p=c.execute("SELECT * FROM products").fetchone(); b=c.execute("SELECT * FROM buyers").fetchone()
        score,status,reasons=e.evaluate(p,b)
        self.assertEqual(score,100); self.assertEqual(status,"QUALIFIED_EXISTING_BUYER")
    def test_use_case_mismatch_does_not_qualify(self):
        with e.connect() as c:
            c.execute("UPDATE buyers SET use_case_key='payroll'")
            p=c.execute("SELECT * FROM products").fetchone(); b=c.execute("SELECT * FROM buyers").fetchone()
        self.assertNotEqual(e.evaluate(p,b)[1],"QUALIFIED_EXISTING_BUYER")
    def test_missing_purchase_proof_does_not_qualify(self):
        with e.connect() as c:
            c.execute("UPDATE buyers SET purchase_evidence_type='TENDER_ONLY'")
            p=c.execute("SELECT * FROM products").fetchone(); b=c.execute("SELECT * FROM buyers").fetchone()
        self.assertNotEqual(e.evaluate(p,b)[1],"QUALIFIED_EXISTING_BUYER")
    def test_stale_usage_does_not_qualify(self):
        old=(date.today()-timedelta(days=900)).isoformat()
        with e.connect() as c:
            c.execute("UPDATE buyers SET usage_date=?",(old,))
            p=c.execute("SELECT * FROM products").fetchone(); b=c.execute("SELECT * FROM buyers").fetchone()
        self.assertNotEqual(e.evaluate(p,b)[1],"QUALIFIED_EXISTING_BUYER")
    def test_unapproved_product_blocks(self):
        with e.connect() as c:
            c.execute("UPDATE products SET owner_approved=0")
            p=c.execute("SELECT * FROM products").fetchone(); b=c.execute("SELECT * FROM buyers").fetchone()
        self.assertNotEqual(e.evaluate(p,b)[1],"QUALIFIED_EXISTING_BUYER")
    def test_opt_out_blocks(self):
        with e.connect() as c:
            c.execute("UPDATE buyers SET opt_out=1")
            p=c.execute("SELECT * FROM products").fetchone(); b=c.execute("SELECT * FROM buyers").fetchone()
        self.assertNotEqual(e.evaluate(p,b)[1],"QUALIFIED_EXISTING_BUYER")
    def test_draft_is_blocked_for_unqualified_buyer(self):
        e.match_all()
        with e.connect() as c: c.execute("UPDATE buyers SET purchase_evidence_type='TENDER_ONLY'")
        e.match_all()
        with self.assertRaises(ValueError): e.draft("P1","B1")
    def test_draft_only_when_qualified_and_never_sends(self):
        e.match_all(); r=e.draft("P1","B1")
        self.assertEqual(r["status"],"DRAFT_ONLY"); self.assertFalse(r["sender_invoked"])
        self.assertIn("purchase/contract source",r["body"])

if __name__=="__main__": unittest.main()

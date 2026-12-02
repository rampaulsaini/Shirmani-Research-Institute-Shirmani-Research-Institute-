#!/usr/bin/env python3
"""Regression tests for the public production status contract."""
import json
import re
import tempfile
import unittest
from pathlib import Path

from factory.public_production_materializer import materialize_concrete_asset_status
from factory.qc_state_contract import qc_passed, sync_public_qc_state
from factory.supreme_public_production_sync import build_product_row, has_approved_price


class ConcreteAssetStatusTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "generated").mkdir()
        (self.root / "products" / "production").mkdir(parents=True)
        (self.root / "products" / "production" / "a.html").write_text("A", encoding="utf-8")
        (self.root / "products" / "production" / "b.html").write_text("B", encoding="utf-8")
        catalog = {
            "product_count": 2,
            "products": [
                {"id": "a", "asset": "products/production/a.html"},
                {"id": "b", "asset": "products/production/b.html"},
            ],
        }
        (self.root / "generated" / "1000-digital-products.json").write_text(
            json.dumps(catalog), encoding="utf-8"
        )
        # Reproduce the legacy persisted status that caused the production gate to fail.
        (self.root / "generated" / "concrete-product-asset-status.json").write_text(
            json.dumps({"product_assets": 2, "dispatch": "NO"}), encoding="utf-8"
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_refreshes_timestamp_and_counts_real_assets(self):
        timestamp = "2026-10-16T00:00:00+00:00"
        status = materialize_concrete_asset_status(self.root, generated_at=timestamp)
        self.assertEqual(status["generated_at"], timestamp)
        self.assertEqual(status["product_assets"], 2)
        self.assertEqual(status["concrete_product_assets"], 2)
        self.assertEqual(status["catalog_products"], 2)
        self.assertEqual(status["materialization_percent"], 100.0)
        self.assertEqual(status["state"], "READY_FOR_QC")
        self.assertEqual(status["dispatch"], "NO")

    def test_matching_qc_gate_promotes_only_qc_state_not_dispatch(self):
        (self.root / "generated" / "product-qc-gate.json").write_text(json.dumps({
            "catalog_count": 2, "produced_count": 2, "qc_passed": 2,
            "qc_failed": 0, "release_state": "QC_PASS_READY_FOR_DISPATCH"
        }), encoding="utf-8")
        status = materialize_concrete_asset_status(self.root, generated_at="2026-10-16T00:00:00+00:00")
        self.assertEqual(status["state"], "QC_PASSED_AWAITING_DISPATCH")
        self.assertEqual(status["qc_state"], "QC_PASSED")
        self.assertEqual(status["dispatch"], "NO")

    def test_stale_or_mismatched_qc_does_not_promote_status(self):
        (self.root / "generated" / "product-qc-gate.json").write_text(json.dumps({
            "catalog_count": 2, "produced_count": 2, "qc_passed": 1,
            "qc_failed": 0, "release_state": "QC_PASS_READY_FOR_DISPATCH"
        }), encoding="utf-8")
        status = materialize_concrete_asset_status(self.root, generated_at="2026-10-16T00:00:00+00:00")
        self.assertEqual(status["state"], "READY_FOR_QC")
        self.assertEqual(status["qc_state"], "READY_FOR_QC")
        self.assertEqual(status["dispatch"], "NO")

    def test_missing_asset_is_not_counted_as_produced(self):
        (self.root / "products" / "production" / "b.html").unlink()
        status = materialize_concrete_asset_status(self.root, generated_at="2026-10-16T00:00:00+00:00")
        self.assertEqual(status["product_assets"], 1)
        self.assertEqual(status["materialization_percent"], 50.0)
        self.assertEqual(status["state"], "IN_PROGRESS")

    def test_path_traversal_asset_is_not_counted(self):
        catalog_path = self.root / "generated" / "1000-digital-products.json"
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        catalog["products"][0]["asset"] = "../outside.html"
        catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
        status = materialize_concrete_asset_status(self.root, generated_at="2026-10-16T00:00:00+00:00")
        self.assertEqual(status["product_assets"], 1)



class QCStateContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "generated").mkdir()
        (self.root / "generated" / "concrete-product-asset-status.json").write_text(
            json.dumps({"state": "READY_FOR_QC", "dispatch": "NO"}), encoding="utf-8"
        )
        (self.root / "generated" / "live-production-state.json").write_text(
            json.dumps({
                "current_catalog_pending": 0,
                "dispatch_released": 0,
                "sales_claimed": 0,
                "payment_claimed": 0,
                "independent_verification_claimed": 0,
            }), encoding="utf-8"
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_qc_pass_promotes_only_qc_state_not_dispatch_or_revenue(self):
        qc = {
            "catalog_count": 2, "produced_count": 2, "qc_passed": 2, "qc_failed": 0,
            "release_state": "QC_PASS_READY_FOR_DISPATCH", "dispatch_default": "NO",
            "generated_at": "2026-10-23T00:00:00+00:00",
            "integrity": {"deterministic_qc": True, "sale_claim": False},
        }
        self.assertTrue(qc_passed(qc, 2))
        (self.root / "generated" / "product-qc-gate.json").write_text(
            json.dumps(qc), encoding="utf-8"
        )
        self.assertTrue(sync_public_qc_state(self.root, 2))
        status = json.loads((self.root / "generated" / "concrete-product-asset-status.json").read_text())
        live = json.loads((self.root / "generated" / "live-production-state.json").read_text())
        self.assertEqual(status["state"], "QC_PASSED")
        self.assertEqual(status["qc_state"], "QC_PASSED")
        self.assertEqual(status["qc_passed"], 2)
        self.assertEqual(status["qc_failed"], 0)
        self.assertEqual(live["qc_state"], "QC_PASSED")
        self.assertEqual(live["state"], "QC_PASSED_AWAITING_DISPATCH")
        self.assertEqual(live["dispatch_released"], 0)
        self.assertEqual(live["sales_claimed"], 0)
        self.assertEqual(live["payment_claimed"], 0)
        self.assertEqual(live["independent_verification_claimed"], 0)

    def test_qc_refresh_preserves_existing_downstream_counters(self):
        counters = {
            "dispatch_released": 7,
            "sales_claimed": 3,
            "payment_claimed": 2,
            "independent_verification_claimed": 4,
        }
        live_path = self.root / "generated" / "live-production-state.json"
        live_path.write_text(json.dumps({"current_catalog_pending": 0, **counters}), encoding="utf-8")
        qc = {
            "catalog_count": 2, "produced_count": 2, "qc_passed": 2, "qc_failed": 0,
            "release_state": "QC_PASS_READY_FOR_DISPATCH", "dispatch_default": "NO",
            "generated_at": "2026-11-01T00:00:00+00:00",
            "integrity": {"deterministic_qc": True, "sale_claim": False},
        }
        (self.root / "generated" / "product-qc-gate.json").write_text(json.dumps(qc), encoding="utf-8")
        self.assertTrue(sync_public_qc_state(self.root, 2))
        live = json.loads(live_path.read_text(encoding="utf-8"))
        for key, value in counters.items():
            self.assertEqual(live[key], value, f"QC refresh must preserve {key}")

    def test_production_writers_do_not_hard_reset_downstream_counters(self):
        root = Path(__file__).resolve().parents[1]
        paths = [
            "factory/reconcile_production_truth.py",
            "factory/production_materializer.py",
            "factory/incremental_product_production.py",
            "factory/autonomous_product_batch_factory.py",
            ".github/workflows/shirmani-continuous-concrete-production.yml",
        ]
        for relative in paths:
            source = (root / relative).read_text(encoding="utf-8")
            for key in ("dispatch_released", "sales_claimed", "payment_claimed", "independent_verification_claimed"):
                self.assertNotRegex(source, rf'"{key}"\\s*:\\s*0', f"{relative} must preserve {key}, not hard-reset it")

    def test_incomplete_or_failed_qc_never_promotes_public_state(self):
        qc = {
            "catalog_count": 2, "produced_count": 2, "qc_passed": 1, "qc_failed": 1,
            "release_state": "QC_REVIEW_REQUIRED", "dispatch_default": "NO",
            "integrity": {"deterministic_qc": True, "sale_claim": False},
        }
        self.assertFalse(qc_passed(qc, 2))
        (self.root / "generated" / "product-qc-gate.json").write_text(
            json.dumps(qc), encoding="utf-8"
        )
        self.assertFalse(sync_public_qc_state(self.root, 2))
        status = json.loads((self.root / "generated" / "concrete-product-asset-status.json").read_text())
        live = json.loads((self.root / "generated" / "live-production-state.json").read_text())
        self.assertEqual(status["state"], "QC_REVIEW_REQUIRED")
        self.assertEqual(live["qc_state"], "QC_REVIEW_REQUIRED")
        self.assertEqual(live["dispatch_released"], 0)
        self.assertEqual(live["sales_claimed"], 0)
        self.assertEqual(live["payment_claimed"], 0)


    def test_integrity_repair_reconciles_qc_after_placeholder_write(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github" / "workflows" / "production-state-integrity-repair.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            'cp "$GITHUB_WORKSPACE/factory/qc_state_contract.py" factory/qc_state_contract.py',
            workflow,
        )
        self.assertLess(
            workflow.index('(gen/"four-stage-production-status.json")'),
            workflow.index("sync_public_qc_state"),
        )
        self.assertIn("PUBLIC_STATE_FAIL", workflow)

    def test_publication_pr_reconciles_qc_after_final_live_state_write(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github" / "workflows" / "production-state-publication-pr.yml").read_text(
            encoding="utf-8"
        )
        self.assertLess(
            workflow.index('(root / "generated/live-production-state.json").write_text'),
            workflow.index("sync_public_qc_state(root, target)"),
        )
        self.assertIn('status.get("qc_state") != expected_qc_state', workflow)
        self.assertIn("QC must not imply dispatch, sales, payment, or verification", workflow)


class CommercialReadinessTests(unittest.TestCase):
    def test_unapproved_price_is_quote_required(self):
        product = {"id": "SP-0001", "name": "Starter Tool", "price_inr": 99}
        row = build_product_row(product, "products/production/sp-0001.html", "2026-10-21T00:00:00+00:00")
        self.assertEqual(row["name"], "Starter Tool")
        self.assertEqual(row["sale_state"], "QUOTE_REQUIRED")
        self.assertEqual(row["commercial_status"], "QUOTE_REQUIRED")
        self.assertFalse(row["payment_enabled"])
        self.assertFalse(has_approved_price(product))

    def test_legacy_price_approved_flag_never_enables_order_or_payment(self):
        legacy_approved = {
            "id": "SP-0002", "name": "Research Tool", "price_inr": 199,
            "commercial_status": "PRICE_APPROVED",
        }
        row = build_product_row(
            legacy_approved, "products/production/sp-0002.html",
            "2026-10-21T00:00:00+00:00",
        )
        self.assertEqual(row["sale_state"], "QUOTE_REQUIRED")
        self.assertEqual(row["commercial_status"], "QUOTE_REQUIRED")
        self.assertFalse(row["payment_enabled"])
        self.assertIsNone(row["price_inr"])
        self.assertIsNone(row["offer_price_inr"])
        self.assertFalse(has_approved_price(legacy_approved))

    def test_zero_or_invalid_price_cannot_be_approved(self):
        for amount in (0, -1, None, "not-a-price", float("nan"), float("inf")):
            product = {"id": "SP-0003", "commercial_status": "PRICE_APPROVED", "price_inr": amount}
            self.assertFalse(has_approved_price(product), msg=f"unexpectedly approved price: {amount!r}")
            row = build_product_row(product, "products/production/sp-0003.html", "2026-10-21T00:00:00+00:00")
            self.assertEqual(row["sale_state"], "QUOTE_REQUIRED")
            self.assertFalse(row["payment_enabled"])




class LegacyCommerceRouteTests(unittest.TestCase):
    def test_legacy_order_and_showroom_pages_are_non_transactional(self):
        root = Path(__file__).resolve().parents[1]
        expectations = {
            "product-order.html": "ऑर्डर और भुगतान अस्थायी रूप से बंद हैं",
            "showroom.html": "पुराना public showroom निष्क्रिय है",
            "funding-appeal.html": "पुराना public funding route निष्क्रिय है",
            "public-production-live.html": "पुराना public telemetry/payment route निष्क्रिय है",
            "supreme-public-production-portal.html": "पुराना public production portal निष्क्रिय है",
            "omniverse-digital-archive.html": "पुराना public archive/support route निष्क्रिय है",
            "services/writing-research-enquiry.html": "पुराना service enquiry route निष्क्रिय है",
            "services-writing-research.html": "पुराना Writing & Research service page निष्क्रिय है",
            "writing-research-sales.html": "पुराना Writing & Research sales page निष्क्रिय है",
            "writing-research-portfolio.html": "पुराना public Writing & Research portfolio निष्क्रिय है",
            "showroom/public-order-scope-builder.html": "पुराना public order/scope builder निष्क्रिय है",
            "showroom/first-client-pilot-desk.html": "पुराना First Client Pilot Desk निष्क्रिय है",
            "showroom/revenue-first-service-desk.html": "पुराना Revenue-First Service Desk निष्क्रिय है",
            "showroom/global-product-sales-desk.html": "पुराना Global Product Sales Desk निष्क्रिय है",
            "supreme-clean-showroom.html": "पुराना Heart-View showroom निष्क्रिय है",
            "public-showroom.html": "पुराना public showroom निष्क्रिय है",
            "supreme-showroom.html": "पुराना Supreme Showroom निष्क्रिय है",
            "showroom-supreme-public-view.html": "पुराना Supreme Public View निष्क्रिय है",
            "showroom-public-interface.html": "पुराना public showroom interface निष्क्रिय है",
            "public-interface-v3.html": "पुराना public interface v3 निष्क्रिय है",
            "showroom-public.html": "पुराना public showroom निष्क्रिय है",
            "supreme-public-production-showroom.html": "पुराना Public Production Showroom निष्क्रिय है",
            "showroom/public-product-showroom.html": "पुराना Public Product Showroom निष्क्रिय है",
            "supreme-marking-hub.html": "पुराना Supreme Marking Hub निष्क्रिय है",
            "first-paid-pilot-offer.html": "यह पुराना सेवा-पृष्ठ निष्क्रिय है",
            "writing-research-enquiry.html": "यह पुराना सेवा-पृष्ठ निष्क्रिय है",
        }
        forbidden = (
            "<form", "upi://pay", "paypal.me/", "wa.me/", "mailto:",
            "showroom-payment-qr", "qr payment", "price_approved",
        )
        for relative, marker in expectations.items():
            source = (root / relative).read_text(encoding="utf-8").casefold()
            self.assertIn("noindex,nofollow", source, relative)
            self.assertIn(marker.casefold(), source, relative)
            for token in forbidden:
                self.assertNotIn(token, source, f"{relative} must not expose {token!r}")
            self.assertIsNone(
                re.search(r"(?i)\\b[a-z0-9._-]{2,}@[a-z0-9.-]+\\b", source),
                f"{relative} must not expose an email or payment identifier",
            )


if __name__ == "__main__":
    unittest.main()

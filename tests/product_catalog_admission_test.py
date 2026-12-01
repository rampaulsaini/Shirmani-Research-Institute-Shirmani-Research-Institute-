import unittest

from factory.catalog_admission import (
    APPROVED_DELIVERY_MODE,
    APPROVED_PAYMENT_MODE,
    APPROVED_STATUS,
    REQUIRED_EVIDENCE_FIELDS,
    admitted_public_offers,
    is_publicly_admitted,
)


def approved_offer():
    offer = {
        "id": "TEST-001",
        "name": "Institutional Data Validation Pack",
        "delivery": "digital-tool",
        "price_inr": 499,
        "commercial_admission": APPROVED_STATUS,
        "payment_mode": APPROVED_PAYMENT_MODE,
        "delivery_mode": APPROVED_DELIVERY_MODE,
        "checkout_url": "https://checkout.example.invalid/test",
        "delivery_route": "products/deliverables/test-001",
    }
    offer.update({field: f"evidence/{field}.md" for field in REQUIRED_EVIDENCE_FIELDS})
    return offer


class CatalogAdmissionTests(unittest.TestCase):
    def test_unmarked_candidate_is_not_public(self):
        candidate = approved_offer()
        candidate.pop("commercial_admission")
        self.assertFalse(is_publicly_admitted(candidate))

    def test_manual_payment_or_dispatch_is_not_autonomous(self):
        offer = approved_offer()
        offer["payment_mode"] = "MANUAL_UPI"
        self.assertFalse(is_publicly_admitted(offer))
        offer = approved_offer()
        offer["delivery_mode"] = "MANUAL_DISPATCH"
        self.assertFalse(is_publicly_admitted(offer))

    def test_missing_any_required_evidence_blocks_publication(self):
        for field in REQUIRED_EVIDENCE_FIELDS:
            offer = approved_offer()
            offer.pop(field)
            with self.subTest(field=field):
                self.assertFalse(is_publicly_admitted(offer))

    def test_free_or_invalid_price_is_not_a_paid_offer(self):
        for price in (0, -1, None, "499", True):
            offer = approved_offer()
            offer["price_inr"] = price
            with self.subTest(price=price):
                self.assertFalse(is_publicly_admitted(offer))

    def test_admitted_offer_is_flattened_with_lane_metadata(self):
        catalog = {
            "lanes": [
                {
                    "id": "institutional-tools",
                    "priority": 1,
                    "offers": [approved_offer(), {"id": "DRAFT-001", "name": "Draft"}],
                }
            ]
        }
        result = admitted_public_offers(catalog)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["id"], "TEST-001")
        self.assertEqual(result[0]["lane"], "institutional-tools")
        self.assertEqual(result[0]["priority"], 1)

    def test_empty_public_catalogue_keeps_enquiry_and_payment_closed(self):
        from pathlib import Path

        root = Path(__file__).resolve().parents[1]
        source = (root / "factory/product_catalog_materializer.py").read_text(encoding="utf-8")
        self.assertNotIn("writing-research-enquiry.html", source)
        self.assertIn("ग्राहक enquiry और भुगतान मार्ग बंद हैं", source)

    def test_current_registry_fails_closed_until_evidence_is_approved(self):
        import json
        from pathlib import Path

        root = Path(__file__).resolve().parents[1]
        catalog = json.loads((root / "factory/product-catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(admitted_public_offers(catalog), [])


if __name__ == "__main__":
    unittest.main()

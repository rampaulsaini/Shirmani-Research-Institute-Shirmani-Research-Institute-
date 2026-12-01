"""Fail-closed admission rules for the public autonomous commercial catalogue.

A catalogue record is public only when its owner-reviewed evidence references,
commercial terms, payment mode, and delivery mode are all explicitly present.
This module checks admission metadata; it does not independently authenticate
the referenced evidence. Approval remains a separately reviewed release action.
"""
from __future__ import annotations

from typing import Any

APPROVED_STATUS = "APPROVED_AUTONOMOUS"
APPROVED_PAYMENT_MODE = "AUTOMATED_PROVIDER_CHECKOUT"
APPROVED_DELIVERY_MODE = "AUTOMATED_VERIFIED"

REQUIRED_EVIDENCE_FIELDS = (
    "buyer_need_evidence_ref",
    "deliverable_evidence_ref",
    "functional_test_evidence_ref",
    "delivery_test_evidence_ref",
    "rights_review_evidence_ref",
    "privacy_review_evidence_ref",
    "cost_model_evidence_ref",
    "commercial_terms_approval_ref",
    "payment_checkout_test_ref",
    "support_runbook_ref",
    "release_approval_ref",
)


def is_publicly_admitted(offer: dict[str, Any]) -> bool:
    """Return True only for a paid offer with every autonomous-release gate met."""
    if not isinstance(offer, dict):
        return False
    if offer.get("commercial_admission") != APPROVED_STATUS:
        return False
    if offer.get("payment_mode") != APPROVED_PAYMENT_MODE:
        return False
    if offer.get("delivery_mode") != APPROVED_DELIVERY_MODE:
        return False
    if not isinstance(offer.get("name"), str) or not offer["name"].strip():
        return False
    if not isinstance(offer.get("delivery"), str) or not offer["delivery"].strip():
        return False
    checkout_url = offer.get("checkout_url")
    if not isinstance(checkout_url, str) or not checkout_url.startswith("https://"):
        return False
    delivery_route = offer.get("delivery_route")
    if not isinstance(delivery_route, str) or not delivery_route.strip():
        return False
    price = offer.get("price_inr")
    if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
        return False
    for field in REQUIRED_EVIDENCE_FIELDS:
        value = offer.get(field)
        if not isinstance(value, str) or not value.strip():
            return False
    return True


def admitted_public_offers(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    """Flatten only admitted offers; candidate offers never enter public output."""
    result: list[dict[str, Any]] = []
    for lane in catalog.get("lanes", []):
        if not isinstance(lane, dict):
            continue
        lane_id = lane.get("id")
        priority = lane.get("priority")
        for offer in lane.get("offers", []):
            if is_publicly_admitted(offer):
                result.append({**offer, "lane": lane_id, "priority": priority})
    return result

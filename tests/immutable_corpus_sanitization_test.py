#!/usr/bin/env python3
"""Regression: sanitization must never rewrite the tracked source corpus."""
from __future__ import annotations

import hashlib
import json
import tempfile
from pathlib import Path

from factory import batch_worker


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        corpus = root / "verse-corpus.jsonl"
        framework = root / "framework.json"
        framework.write_text(json.dumps({
            "framework_id": "test-framework",
            "version": "1",
            "claim_classes": ["user_philosophy", "unverified_claim", "creative_expression"],
            "method_stack": ["source_provenance"],
        }), encoding="utf-8")

        original_text = "स्रोत संपर्क: test.person@example.com और 80829 35186"
        row = {
            "id": 1,
            "text": original_text,
            "content_hash": hashlib.sha256(original_text.encode("utf-8")).hexdigest(),
            "framework": {},
            "method_trace": [],
            "claim_class": "legacy",
            "evidence_status": "unknown",
            "human_review_required": False,
        }
        original_bytes = (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")
        corpus.write_bytes(original_bytes)

        old_corpus, old_framework = batch_worker.CORPUS, batch_worker.FRAMEWORK
        try:
            batch_worker.CORPUS = corpus
            batch_worker.FRAMEWORK = framework

            required = batch_worker.repair_generated_corpus_metadata()
            assert required == 1, required
            assert corpus.read_bytes() == original_bytes, "inspection rewrote the tracked corpus"

            derived = batch_worker.corpus_rows()
            assert len(derived) == 1
            assert "test.person@example.com" not in derived[0]["text"]
            assert "80829 35186" not in derived[0]["text"]
            assert derived[0]["content_hash"] == hashlib.sha256(
                derived[0]["text"].encode("utf-8")
            ).hexdigest()
            assert corpus.read_bytes() == original_bytes, "derivative generation rewrote the tracked corpus"
        finally:
            batch_worker.CORPUS = old_corpus
            batch_worker.FRAMEWORK = old_framework

    print("IMMUTABLE_CORPUS_SANITIZATION_TEST: PASS")


if __name__ == "__main__":
    main()

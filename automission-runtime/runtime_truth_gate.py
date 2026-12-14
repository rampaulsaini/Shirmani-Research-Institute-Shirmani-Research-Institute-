"""Read-only evidence report for one Automission runtime database.

This reports the scope of the evidence; an isolated CI heartbeat is not persistent uptime.
"""
from __future__ import annotations

import argparse
import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

def _table_exists(db, name):
    return db.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (name,)
    ).fetchone() is not None

def build_report(db_path: Path, now=None, feeds=None, adapters=None):
    now = now or datetime.now(timezone.utc)
    feeds = list(feeds if feeds is not None else [])
    adapters = dict(adapters if adapters is not None else {})
    report = {
        "schema_version": "1.0",
        "scope": "isolated_ci_smoke_test",
        "persistent_runtime_uptime_proven": False,
        "source_feeds": {"configured_count": len(feeds), "configured": bool(feeds)},
        "adapters": adapters,
        "adapter_ready_count": sum(v == "READY" for v in adapters.values()),
        "adapter_count": len(adapters),
        "heartbeat": {"present": False, "status": "MISSING", "age_seconds": None},
        "queue": {"available": False, "pending": None, "review_required": None, "processing": None},
        "execution_receipts": {"available": False, "count": None, "executed_count": None},
        "runtime_events": {"available": False, "count": None, "failure_events": None},
    }
    if not Path(db_path).exists():
        report["gate"] = "BLOCKED"
        report["blockers"] = ["runtime_database_missing"]
        return report

    blockers = []
    with sqlite3.connect(db_path) as db:
        if _table_exists(db, "heartbeats"):
            row = db.execute("SELECT ts,status FROM heartbeats ORDER BY id DESC LIMIT 1").fetchone()
            if row:
                try:
                    ts = datetime.fromisoformat(row[0].replace("Z", "+00:00"))
                    age = max(0, int((now - ts).total_seconds()))
                except (TypeError, ValueError):
                    age = None
                report["heartbeat"] = {
                    "present": True, "status": row[1], "age_seconds": age
                }
                if row[1] != "HEARTBEAT_OK" or age is None or age > 900:
                    blockers.append("heartbeat_not_fresh_or_healthy")
            else:
                blockers.append("heartbeat_missing")
        else:
            blockers.append("heartbeat_table_missing")

        if _table_exists(db, "opportunities"):
            report["queue"] = {
                "available": True,
                "pending": db.execute("SELECT COUNT(*) FROM opportunities WHERE status IN ('DISCOVERED','VERIFIED','QUEUED')").fetchone()[0],
                "review_required": db.execute("SELECT COUNT(*) FROM opportunities WHERE status IN ('REVIEW_REQUIRED','APPROVAL_REQUIRED')").fetchone()[0],
                "processing": db.execute("SELECT COUNT(*) FROM opportunities WHERE status='PROCESSING'").fetchone()[0],
            }
        if _table_exists(db, "execution_receipts"):
            count, executed = db.execute(
                "SELECT COUNT(*), SUM(CASE WHEN status='EXECUTED' THEN 1 ELSE 0 END) FROM execution_receipts"
            ).fetchone()
            report["execution_receipts"] = {
                "available": True, "count": count, "executed_count": executed or 0
            }
        if _table_exists(db, "events"):
            count = db.execute("SELECT COUNT(*) FROM events").fetchone()[0]
            failures = db.execute(
                "SELECT COUNT(*) FROM events WHERE kind IN ('runtime_error','fatal_runtime_error')"
            ).fetchone()[0]
            report["runtime_events"] = {
                "available": True, "count": count, "failure_events": failures
            }
            if failures:
                blockers.append("runtime_failure_events_present")

    if not feeds:
        blockers.append("no_source_feeds_configured")
    if not adapters or not any(v == "READY" for v in adapters.values()):
        blockers.append("no_income_adapter_ready")
    report["blockers"] = sorted(set(blockers))
    report["gate"] = "PASS" if not blockers else "LIMITED"
    report["interpretation"] = (
        "This is a one-cycle isolated CI check; it does not establish a continuously running worker, "
        "live deployment, independent verification, customer sales, or income."
    )
    return report

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default=os.getenv("AUTOMISSION_STATE_DIR", "automission-runtime/state") + "/automission.db")
    parser.add_argument("--output", default="generated/automission/runtime-truth-gate.json")
    args = parser.parse_args()

    from sources import configured_sources
    from connectors import health_all

    report = build_report(Path(args.db), feeds=configured_sources(), adapters=health_all())
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

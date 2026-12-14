import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from runtime_truth_gate import build_report

def test_missing_database_is_blocked(tmp_path):
    result = build_report(tmp_path / "missing.db", feeds=[], adapters={})
    assert result["gate"] == "BLOCKED"
    assert "runtime_database_missing" in result["blockers"]

def test_smoke_cycle_is_limited_without_external_sources_or_adapters(tmp_path):
    db_path = tmp_path / "runtime.db"
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE heartbeats (id INTEGER PRIMARY KEY, ts TEXT, status TEXT, pid INTEGER)")
        db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, ts TEXT, kind TEXT, payload TEXT)")
        db.execute("CREATE TABLE execution_receipts (id INTEGER PRIMARY KEY, ts TEXT, channel TEXT, action TEXT, status TEXT, details TEXT)")
        db.execute("CREATE TABLE opportunities (id TEXT, status TEXT)")
        db.execute("INSERT INTO heartbeats(ts,status,pid) VALUES(?,?,?)", ("2026-12-14T00:00:00+00:00", "HEARTBEAT_OK", 1))
        db.execute("INSERT INTO opportunities VALUES('q1','REVIEW_REQUIRED')")
    now = datetime(2026, 12, 14, 0, 1, tzinfo=timezone.utc)
    result = build_report(db_path, now=now, feeds=[], adapters={"employment": "NOT_READY"})
    assert result["heartbeat"]["present"] is True
    assert result["heartbeat"]["age_seconds"] == 60
    assert result["queue"]["review_required"] == 1
    assert result["gate"] == "LIMITED"
    assert "no_source_feeds_configured" in result["blockers"]
    assert "no_income_adapter_ready" in result["blockers"]
    assert result["persistent_runtime_uptime_proven"] is False

def test_ready_report_requires_heartbeat_sources_and_adapter(tmp_path):
    db_path = tmp_path / "runtime.db"
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE heartbeats (id INTEGER PRIMARY KEY, ts TEXT, status TEXT, pid INTEGER)")
        db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, ts TEXT, kind TEXT, payload TEXT)")
        db.execute("CREATE TABLE execution_receipts (id INTEGER PRIMARY KEY, ts TEXT, channel TEXT, action TEXT, status TEXT, details TEXT)")
        db.execute("CREATE TABLE opportunities (id TEXT, status TEXT)")
        db.execute("INSERT INTO heartbeats(ts,status,pid) VALUES(?,?,?)", ("2026-12-14T00:00:00+00:00", "HEARTBEAT_OK", 1))
    now = datetime(2026, 12, 14, 0, 1, tzinfo=timezone.utc)
    result = build_report(db_path, now=now, feeds=["https://example.org/feed.json"], adapters={"employment": "READY"})
    assert result["gate"] == "PASS"
    assert result["adapter_ready_count"] == 1
    assert result["persistent_runtime_uptime_proven"] is False

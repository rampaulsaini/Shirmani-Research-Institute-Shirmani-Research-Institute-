#!/usr/bin/env python3
"""Read-only SRI Automission control-plane inventory and GitHub Actions health snapshot.

This reports observed workflow configuration and the latest runs visible in one
GitHub Actions API page. It does not dispatch workflows, alter production, or
promote products, payments, deliveries, or verification claims.
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / ".github" / "workflows"
OUTPUT = ROOT / "generated" / "automission" / "control-plane.json"
API_PAGE_SIZE = 100

LANES = {
    "security": ("security", "secret", "dependency", "backup", "recovery"),
    "revenue": ("income", "revenue", "sales", "payment", "enquiry", "customer"),
    "verification": ("verification", "verify", "review", "evidence", "truth"),
    "showroom": ("showroom", "publisher", "public-catalog", "store"),
    "media": ("media", "video", "visual", "character", "voice", "avatar"),
    "product": ("product", "catalog", "production", "factory", "qc"),
    "research": ("research", "knowledge", "nlp", "reasoning", "archive"),
    "platform": ("platform", "api", "social", "yatharth", "federation"),
    "continuity": ("continuity", "heartbeat", "monitor", "health", "watchdog"),
    "automation": ("automission", "automation", "orchestrator", "omni"),
}


def lane_for(text: str) -> str:
    value = text.lower()
    for lane, words in LANES.items():
        if any(word in value for word in words):
            return lane
    return "other"


def inventory_workflows() -> list[dict]:
    rows = []
    if not WORKFLOW_DIR.is_dir():
        return rows
    for path in sorted((*WORKFLOW_DIR.glob("*.yml"), *WORKFLOW_DIR.glob("*.yaml"))):
        source = path.read_text(encoding="utf-8")
        match = re.search(r"^name:\s*(.+?)\s*$", source, re.MULTILINE)
        name = match.group(1).strip().strip("\\"'") if match else path.stem
        crons = re.findall(r"^\s*-\s*cron:\s*['\\"]?([^'\\"]+)['\\"]?\s*$", source, re.MULTILINE)
        triggers = []
        for key in ("schedule", "workflow_dispatch", "push", "pull_request", "issues", "workflow_call", "repository_dispatch"):
            if re.search(r"^\s{0,4}" + re.escape(key) + r":", source, re.MULTILINE):
                triggers.append(key)
        rows.append({
            "file": path.relative_to(ROOT).as_posix(),
            "name": name,
            "lane": lane_for(path.stem + " " + name),
            "triggers": triggers,
            "cron_expressions": crons,
            "scheduled": bool(crons),
            "manual_dispatch": "workflow_dispatch" in triggers,
            "has_concurrency": bool(re.search(r"^concurrency:", source, re.MULTILINE)),
            "has_permissions": bool(re.search(r"^permissions:", source, re.MULTILINE)),
            "has_job_timeout": "timeout-minutes:" in source,
        })
    return rows


def fetch_recent_runs(repository: str, token: str) -> tuple[dict | None, str]:
    if not repository or not token:
        return None, "NOT_AVAILABLE_MISSING_REPOSITORY_OR_TOKEN"
    url = f"https://api.github.com/repos/{repository}/actions/runs?per_page={API_PAGE_SIZE}&exclude_pull_requests=true"
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "SRI-Automission-Control-Plane",
    })
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8")), "AVAILABLE"
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        return None, f"NOT_AVAILABLE_{type(exc).__name__}"


def build_report() -> dict:
    workflows = inventory_workflows()
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    payload, api_state = fetch_recent_runs(repository, os.environ.get("GITHUB_TOKEN", ""))
    runs = payload.get("workflow_runs", []) if payload else []
    latest_by_workflow: dict[str, dict] = {}
    for run in runs:
        key = str(run.get("workflow_id", ""))
        if key and key not in latest_by_workflow:
            latest_by_workflow[key] = run

    for row in workflows:
        row["workflow_id"] = None
        row["latest_observed_run"] = None
    # Workflow IDs are not embedded in YAML; map them from the API's workflow name.
    by_name: dict[str, list[dict]] = {}
    for run in runs:
        by_name.setdefault(str(run.get("name", "")), []).append(run)
    for row in workflows:
        candidates = by_name.get(row["name"], [])
        if candidates:
            latest = candidates[0]
            row["workflow_id"] = latest.get("workflow_id")
            row["latest_observed_run"] = {
                "id": latest.get("id"),
                "event": latest.get("event"),
                "status": latest.get("status"),
                "conclusion": latest.get("conclusion"),
                "created_at": latest.get("created_at"),
                "html_url": latest.get("html_url"),
            }

    conclusions = Counter((r.get("conclusion") or r.get("status") or "unknown") for r in runs)
    lane_counts = Counter(row["lane"] for row in workflows)
    failures = [
        {"name": r.get("name"), "conclusion": r.get("conclusion"), "created_at": r.get("created_at"), "html_url": r.get("html_url")}
        for r in runs if r.get("conclusion") in {"failure", "cancelled", "timed_out", "action_required"}
    ]
    failures = failures[:20]
    return {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "repository": repository or "UNKNOWN",
        "mode": "READ_ONLY_OBSERVABILITY",
        "api_state": api_state,
        "run_sample": {"page_size": API_PAGE_SIZE, "observed_count": len(runs), "conclusions": dict(sorted(conclusions.items()))},
        "workflow_inventory": {
            "total": len(workflows),
            "scheduled": sum(1 for w in workflows if w["scheduled"]),
            "manual_dispatch": sum(1 for w in workflows if w["manual_dispatch"]),
            "with_concurrency": sum(1 for w in workflows if w["has_concurrency"]),
            "with_explicit_permissions": sum(1 for w in workflows if w["has_permissions"]),
            "by_lane": dict(sorted(lane_counts.items())),
        },
        "recent_problem_runs": failures,
        "workflows": workflows,
        "interpretation": {
            "overall": "OBSERVABILITY_SNAPSHOT_NOT_AUTONOMY_CERTIFICATION",
            "limits": [
                "Only the newest API page is sampled; it is not a complete historical ledger.",
                "A workflow definition or successful run does not prove uninterrupted 24/7 operation.",
                "A scheduled trigger does not prove every scheduled cycle completed.",
                "Workflow success is not proof of a product sale, payment, customer delivery, or independent verification.",
                "This control plane is read-only and does not dispatch, merge, deploy, message customers, or spend money.",
            ],
        },
    }


def main() -> int:
    report = build_report()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    inventory = report["workflow_inventory"]
    sample = report["run_sample"]
    summary = [
        "## SRI Automission Control Plane",
        "",
        f"- Generated: {report['generated_at']}",
        f"- Mode: `{report['mode']}`",
        f"- Workflow files: **{inventory['total']}**",
        f"- Scheduled workflows: **{inventory['scheduled']}**",
        f"- Manual-dispatch workflows: **{inventory['manual_dispatch']}**",
        f"- Explicit concurrency controls: **{inventory['with_concurrency']}**",
        f"- Explicit permission blocks: **{inventory['with_explicit_permissions']}**",
        f"- GitHub Actions API: **{report['api_state']}**",
        f"- Recent run sample: **{sample['observed_count']}** (latest API page only)",
        f"- Recent conclusions: `{json.dumps(sample['conclusions'], sort_keys=True)}`",
        "",
        "### Recent failures / cancellations",
    ]
    if report["recent_problem_runs"]:
        summary.extend(f"- {r['name']}: {r['conclusion']} — {r.get('html_url') or 'URL unavailable'}" for r in report["recent_problem_runs"])
    else:
        summary.append("- None observed in the sampled API page.")
    summary += [
        "",
        "This is a read-only inventory and recent-run snapshot, not a 24/7 uptime guarantee or 100% autonomy certification.",
        "Sales, payment, dispatch, delivery, and independent verification remain separate evidence-backed states.",
    ]
    summary_text = "\n".join(summary) + "\n"
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as stream:
            stream.write(summary_text)
    print(summary_text)
    print(f"JSON report: {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

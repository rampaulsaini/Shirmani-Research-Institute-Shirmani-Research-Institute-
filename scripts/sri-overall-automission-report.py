#!/usr/bin/env python3
"""Evidence-honest, read-only SRI overall Automission contract report."""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "generated" / "overall-automission-status.json"

REQUIRED = [
    ".github/automission-repositories.json",
    ".github/workflows/supreme-total-orchestrator.yml",
    ".github/workflows/income-command-center.yml",
    ".github/workflows/shirmani-inter-repository-automission.yml",
    ".github/workflows/daily-platform-health-audit.yml",
    "agents/ultra_automission.py",
    "factory/supreme_system_orchestrator.py",
    "factory/verification_promotion_gate.py",
    "income/command-center.json",
    "income/runtime-contract.json",
    "income/runtime-state.json",
    "automission-runtime/worker.py",
    "automission-runtime/docker-compose.yml",
    "showroom-products.json",
    "scripts/showroom-production-check.py",
]

def read_json(rel: str):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))

def main() -> int:
    checks = []
    errors = []
    for rel in REQUIRED:
        ok = (ROOT / rel).is_file()
        checks.append({"name": "required_file:" + rel, "status": "PASS" if ok else "BLOCK"})
        if not ok:
            errors.append("missing_required_file:" + rel)

    products = read_json("showroom-products.json")
    rows = products.get("products")
    product_errors = []
    if not isinstance(rows, list) or not rows:
        product_errors.append("products_must_be_nonempty_list")
    else:
        seen = set()
        for row in rows:
            missing = {"id", "category", "name", "price_inr", "status", "store_url"} - set(row)
            if missing:
                product_errors.append(f"{row.get('id', 'UNKNOWN')}:missing:{','.join(sorted(missing))}")
            if row.get("id") in seen:
                product_errors.append("duplicate_product_id:" + str(row.get("id")))
            seen.add(row.get("id"))
    checks.append({"name": "showroom_catalog_contract", "status": "PASS" if not product_errors else "BLOCK"})
    errors.extend(product_errors)

    income = read_json("income/command-center.json")
    runtime_contract = read_json("income/runtime-contract.json")
    safety_ok = (
        income.get("mode") == "income-first"
        and income.get("gates", {}).get("human_approval_required_for_payment") is True
        and income.get("gates", {}).get("human_approval_required_for_contract") is True
        and runtime_contract.get("mode") == "continuous"
        and runtime_contract.get("safety", {}).get("fabrication_forbidden") is True
        and runtime_contract.get("safety", {}).get("irreversible_actions_require_authorization") is True
    )
    checks.append({"name": "income_and_safety_contracts", "status": "PASS" if safety_ok else "BLOCK"})
    if not safety_ok:
        errors.append("income_or_safety_contract_invalid")

    federation = read_json(".github/automission-repositories.json")
    targets = federation.get("repositories", [])
    valid_targets = [
        x for x in targets
        if x.get("enabled") is True
        and isinstance(x.get("repository"), str)
        and x["repository"].startswith("rampaulsaini/")
        and isinstance(x.get("event_type"), str)
    ]
    federation_ok = bool(valid_targets) and len(valid_targets) == len(targets)
    checks.append({"name": "federation_allowlist", "status": "PASS" if federation_ok else "BLOCK", "enabled_targets": len(valid_targets)})
    if not federation_ok:
        errors.append("federation_allowlist_empty_or_invalid")

    runtime_state = read_json("income/runtime-state.json")
    active_workers = runtime_state.get("active_workers", [])
    last_heartbeat = runtime_state.get("last_heartbeat")
    heartbeat_fresh = False
    if isinstance(last_heartbeat, str) and last_heartbeat.strip():
        try:
            stamp = datetime.fromisoformat(last_heartbeat.replace("Z", "+00:00"))
            heartbeat_fresh = (datetime.now(timezone.utc) - stamp.astimezone(timezone.utc)).total_seconds() <= 900
        except ValueError:
            heartbeat_fresh = False
    runtime_observed = bool(active_workers) and heartbeat_fresh
    runtime_status = "PERSISTENT_WORKER_EVIDENCE_PRESENT" if runtime_observed else "NOT_VERIFIED_NO_FRESH_HOST_HEARTBEAT"

    smoke_records = []
    smoke_log = ROOT / "generated" / "automission-runtime-smoke.log"
    if smoke_log.is_file():
        for line in smoke_log.read_text(encoding="utf-8").splitlines():
            try:
                smoke_records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    smoke_cycle = next((x for x in reversed(smoke_records) if x.get("kind") == "cycle"), {})
    adapter_health = smoke_cycle.get("adapter_health", {})
    adapter_ready = bool(adapter_health) and all(v == "READY" for v in adapter_health.values())
    adapter_status = "ALL_ADAPTERS_READY" if adapter_ready else "ADAPTERS_NOT_READY" if adapter_health else "NOT_REPORTED"

    try:
        import yaml
        workflow_files = sorted((ROOT / ".github" / "workflows").glob("*.yml")) + sorted((ROOT / ".github" / "workflows").glob("*.yaml"))
        workflow_errors = []
        for path in workflow_files:
            try:
                doc = yaml.safe_load(path.read_text(encoding="utf-8"))
                trigger = doc.get("on", doc.get(True)) if isinstance(doc, dict) else None
                if trigger is None or not isinstance(doc.get("jobs"), dict) or not doc["jobs"]:
                    workflow_errors.append(path.name + ":missing_trigger_or_jobs")
            except Exception as exc:
                workflow_errors.append(path.name + ":yaml_error:" + str(exc))
        yaml_ok = bool(workflow_files) and not workflow_errors
        checks.append({"name": "github_actions_workflow_inventory", "status": "PASS" if yaml_ok else "BLOCK", "workflow_files": len(workflow_files)})
        errors.extend(workflow_errors)
    except ImportError:
        workflow_files = []
        checks.append({"name": "github_actions_workflow_inventory", "status": "BLOCK", "reason": "PyYAML_not_installed"})
        errors.append("PyYAML_not_installed")

    contract_ok = not errors
    report = {
        "schema_version": "1.0.0",
        "system": "SHIRMANI_OVERALL_AUTOMISSION",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "github_run_id": os.getenv("GITHUB_RUN_ID"),
        "commit": os.getenv("GITHUB_SHA"),
        "cycle_scope": [
            "research_ai_ml_nlp",
            "income_command_center",
            "product_and_public_showroom",
            "cross_repository_yatharth_federation",
            "independent_verification",
            "security_and_governance",
            "platform_health",
        ],
        "contract_status": "PASS" if contract_ok else "BLOCK",
        "persistent_runtime_status": runtime_status,
        "runtime_truth": {
            "desired_state": runtime_state.get("desired_state"),
            "observed_state": runtime_state.get("observed_state"),
            "active_workers_recorded": len(active_workers),
            "last_heartbeat": last_heartbeat,
            "verified_opportunities_recorded": runtime_state.get("verified_opportunities", 0),
            "verified_income_recorded": runtime_state.get("verified_income", 0),
            "github_actions_is_not_a_persistent_worker": True,
        },
        "income_smoke": {
            "scope": "disposable_one_shot_ci_smoke_not_persistent_runtime",
            "adapter_status": adapter_status,
            "adapter_health": adapter_health,
            "opportunities_accepted": smoke_cycle.get("opportunities_accepted", 0),
            "routed_actions": smoke_cycle.get("routed_actions", 0),
            "outcomes_recorded": smoke_cycle.get("outcomes_recorded", 0),
            "approval_required": smoke_cycle.get("approval_required", 0),
            "queue_depth": smoke_cycle.get("queue_depth", 0),
        },
        "federation": {
            "configured_targets": len(valid_targets),
            "dispatch_credential_presence": "not_read_by_this_report",
            "receipt_is_delivery_acknowledgement_not_independent_verification": True,
        },
        "checks": checks,
        "errors": errors,
        "governance": {
            "fail_closed": True,
            "payment_contract_and_irreversible_actions_require_human_authorization": True,
            "verified_income_requires_evidence": True,
            "no_fabricated_opportunities_or_revenue": True,
            "independent_verification_cannot_be_claimed_from_workflow_success": True,
        },
        "overall_status": (
            "CONTRACTS_PASS_RUNTIME_NOT_VERIFIED_ADAPTERS_NOT_READY"
            if contract_ok and not runtime_observed and adapter_status == "ADAPTERS_NOT_READY"
            else "CONTRACTS_PASS_RUNTIME_NOT_VERIFIED"
            if contract_ok and not runtime_observed
            else "CONTRACTS_AND_RUNTIME_EVIDENCE_PRESENT"
            if contract_ok and runtime_observed
            else "BLOCKED_CONTRACT_FAILURES"
        ),
        "next_actions": (
            ["Provision/activate the persistent Docker worker on an always-on host and record a fresh heartbeat."]
            if not runtime_observed else []
        ) + (
            ["Configure and health-check the authorized source adapters; the one-shot smoke did not find all income lanes ready."]
            if adapter_status != "ALL_ADAPTERS_READY" else []
        ) + (
            ["Confirm federation credential permissions and inspect the next receiver receipt."]
        ),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if contract_ok else 1

if __name__ == "__main__":
    raise SystemExit(main())

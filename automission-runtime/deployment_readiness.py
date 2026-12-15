"""Read-only audit of persistent Automission worker deployment configuration.

A repository blueprint is configuration evidence, never proof that a cloud worker is running.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml


def _load_yaml(path: Path):
    if not path.is_file():
        return None
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def build_report(root: Path, now=None):
    now = now or datetime.now(timezone.utc)
    blockers = []
    render = _load_yaml(root / "render.yaml")
    compose = _load_yaml(root / "automission-runtime/docker-compose.yml")
    services = render.get("services", []) if isinstance(render, dict) else []
    workers = [
        item for item in services
        if isinstance(item, dict)
        and item.get("type") == "worker"
        and item.get("name") == "sri-automission-worker"
    ]
    worker = workers[0] if workers else {}
    compose_services = compose.get("services", {}) if isinstance(compose, dict) else {}
    runtime = compose_services.get("automission", {}) if isinstance(compose_services, dict) else {}
    disk = worker.get("disk", {}) if isinstance(worker, dict) else {}
    dockerfile = root / "automission-runtime/Dockerfile"
    systemd = root / "automission-runtime/systemd/automission.service"

    checks = {
        "render_blueprint_present": (root / "render.yaml").is_file(),
        "named_persistent_worker_declared": bool(worker),
        "docker_runtime_declared": worker.get("runtime") == "docker",
        "worker_dockerfile_exists": dockerfile.is_file() and worker.get("dockerfilePath") == "./automission-runtime/Dockerfile",
        "persistent_disk_declared": bool(disk.get("name") and disk.get("mountPath") and int(disk.get("sizeGB", 0) or 0) > 0),
        "compose_service_present": bool(runtime),
        "compose_restart_policy": runtime.get("restart") == "unless-stopped",
        "compose_state_volume_declared": any(
            isinstance(item, str) and item.split(":", 1)[0] == "automission_state"
            for item in runtime.get("volumes", [])
        ),
        "compose_healthcheck_declared": bool(runtime.get("healthcheck", {}).get("test")),
        "systemd_bootstrap_unit_present": systemd.is_file(),
    }
    if not checks["named_persistent_worker_declared"]:
        blockers.append("render_worker_service_not_declared")
    if not checks["worker_dockerfile_exists"]:
        blockers.append("worker_dockerfile_mapping_missing")
    if not checks["persistent_disk_declared"]:
        blockers.append("persistent_disk_not_declared")
    if not checks["compose_restart_policy"] or not checks["compose_healthcheck_declared"]:
        blockers.append("compose_supervision_or_healthcheck_missing")
    if not checks["compose_state_volume_declared"]:
        blockers.append("compose_persistent_state_volume_missing")

    configured = all(checks.values())
    return {
        "schema_version": "1.0",
        "project": "Shirmani Research Institute",
        "generated_at": now.astimezone(timezone.utc).isoformat(),
        "gate": "CONFIGURED_NOT_DEPLOYMENT_VERIFIED" if configured else "BLOCKED",
        "checks": checks,
        "configured_worker_count": len(workers),
        "render_worker_plan": worker.get("plan") if worker else None,
        "render_worker_region": worker.get("region") if worker else None,
        "persistent_runtime": {
            "live_worker_status": "UNVERIFIED_NOT_QUERIED",
            "heartbeat_status": "NOT_OBSERVED",
            "persistent_runtime_uptime_proven": False,
            "health_endpoint_checked": False,
        },
        "blockers": sorted(set(blockers)),
        "authorization_boundary": {
            "deployment_performed": False,
            "cloud_resources_created_or_changed": False,
            "paid_resource_provisioning_authorized": False,
            "owner_approval_required_before_provisioning": True,
        },
        "truth_boundary": (
            "This report validates repository deployment configuration only. "
            "It does not query Render, prove that a worker is deployed or running, "
            "or establish persistent uptime, income, sales, payments, or delivery."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--output", default="generated/automission/deployment-readiness.json")
    args = parser.parse_args()
    report = build_report(Path(args.root))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

from datetime import datetime, timezone
from pathlib import Path

from deployment_readiness import build_report


def write_blueprint(root: Path, render_text=None):
    (root / "automission-runtime/systemd").mkdir(parents=True)
    (root / "automission-runtime").mkdir(exist_ok=True)
    (root / "render.yaml").write_text(
        render_text or """services:
  - type: worker
    name: sri-automission-worker
    runtime: docker
    plan: starter
    region: singapore
    dockerfilePath: ./automission-runtime/Dockerfile
    disk:
      name: sri-automission-state
      mountPath: /app/automission-runtime/state
      sizeGB: 1
""",
        encoding="utf-8",
    )
    (root / "automission-runtime/docker-compose.yml").write_text(
        """services:
  automission:
    restart: unless-stopped
    volumes:
      - automission_state:/app/automission-runtime/state
    healthcheck:
      test: ["CMD", "python", "healthcheck.py"]
volumes:
  automission_state:
""",
        encoding="utf-8",
    )
    (root / "automission-runtime/Dockerfile").write_text("FROM python:3.12-slim\\n", encoding="utf-8")
    (root / "automission-runtime/systemd/automission.service").write_text("[Service]\\n", encoding="utf-8")


def test_complete_blueprint_is_configuration_only_not_live_proof(tmp_path):
    write_blueprint(tmp_path)
    report = build_report(tmp_path, now=datetime(2026, 12, 15, tzinfo=timezone.utc))
    assert report["gate"] == "CONFIGURED_NOT_DEPLOYMENT_VERIFIED"
    assert all(report["checks"].values())
    assert report["persistent_runtime"]["live_worker_status"] == "UNVERIFIED_NOT_QUERIED"
    assert report["persistent_runtime"]["persistent_runtime_uptime_proven"] is False
    assert report["authorization_boundary"]["deployment_performed"] is False
    assert report["authorization_boundary"]["paid_resource_provisioning_authorized"] is False


def test_missing_render_worker_is_blocked(tmp_path):
    write_blueprint(tmp_path, render_text="services: []\\n")
    report = build_report(tmp_path)
    assert report["gate"] == "BLOCKED"
    assert "render_worker_service_not_declared" in report["blockers"]


def test_missing_persistent_disk_is_blocked(tmp_path):
    write_blueprint(tmp_path, render_text="""services:
  - type: worker
    name: sri-automission-worker
    runtime: docker
    dockerfilePath: ./automission-runtime/Dockerfile
""")
    report = build_report(tmp_path)
    assert report["gate"] == "BLOCKED"
    assert "persistent_disk_not_declared" in report["blockers"]

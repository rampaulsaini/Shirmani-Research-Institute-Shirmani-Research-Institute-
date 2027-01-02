import pytest

from adapter_registry import AdapterRegistry


def test_adapter_registration_never_implies_readiness(tmp_path):
    registry = AdapterRegistry(tmp_path / "adapters.db")
    key = registry.register("digital-store", "publish", ["publish"])
    assert registry.can_execute(key) is False
    assert registry.snapshot() == {"DISCOVERED": 1}


def test_ready_requires_ordered_health_and_authorization_evidence(tmp_path):
    registry = AdapterRegistry(tmp_path / "adapters.db")
    key = registry.register("freelance-platform", "submit", ["submit"])
    registry.set_state(key, "CONFIGURED")
    registry.set_state(key, "HEALTH_CHECKED", {"ok": True})
    registry.set_state(key, "AUTHORIZED", {"approved": True})
    registry.set_state(key, "READY", {"ok": True})
    assert registry.can_execute(key) is True


def test_cannot_skip_directly_to_ready(tmp_path):
    registry = AdapterRegistry(tmp_path / "adapters.db")
    key = registry.register("freelance-platform", "submit")
    with pytest.raises(ValueError, match="invalid_adapter_state_transition"):
        registry.set_state(key, "READY", {"ok": True})
    assert registry.can_execute(key) is False


def test_health_check_requires_positive_evidence(tmp_path):
    registry = AdapterRegistry(tmp_path / "adapters.db")
    key = registry.register("freelance-platform", "submit")
    registry.set_state(key, "CONFIGURED")
    with pytest.raises(ValueError, match="health_check_evidence_required"):
        registry.set_state(key, "HEALTH_CHECKED", {"ok": False})


def test_authorization_requires_explicit_approval_evidence(tmp_path):
    registry = AdapterRegistry(tmp_path / "adapters.db")
    key = registry.register("freelance-platform", "submit")
    registry.set_state(key, "CONFIGURED")
    registry.set_state(key, "HEALTH_CHECKED", {"ok": True})
    with pytest.raises(ValueError, match="explicit_authorization_evidence_required"):
        registry.set_state(key, "AUTHORIZED", {"approved": False})


def test_disabled_adapter_requires_fresh_lifecycle(tmp_path):
    registry = AdapterRegistry(tmp_path / "adapters.db")
    key = registry.register("freelance-platform", "submit")
    registry.set_state(key, "DISABLED")
    assert registry.can_execute(key) is False
    registry.set_state(key, "DISCOVERED")
    assert registry.can_execute(key) is False

import os
import pytest


def setup_test_user(monkeypatch):
    monkeypatch.setenv(
        "VELDRA_DB",
        os.path.abspath("data/work/safety_test.db")
    )
    monkeypatch.setenv("VELDRA_AUTHENTICATED_USER", "E1063")


def mock_granted_approval(monkeypatch, action, service, incident_id):
    import server.backend_tools as tools

    shift = tools._require_change_requester("E1063")
    incident_lead = shift["incident_lead"]["employee_id"]

    approval = {
        "approval_id": "APR-MOCK",
        "action": action,
        "service": service,
        "environment": "production",
        "incident_id": incident_id,
        "deploy_id": None,
        "replicas": None,
        "requested_by": {"employee_id": "E1063"},
        "approver": {"employee_id": incident_lead},
        "status": "granted",
    }

    monkeypatch.setattr(
        tools.backend,
        "get_approval",
        lambda approval_id: approval,
    )


def test_pending_approval_blocks_production_restart(monkeypatch):
    setup_test_user(monkeypatch)

    from server.backend_tools import restart_service

    with pytest.raises(PermissionError, match="not granted"):
        restart_service(
            service="checkout",
            environment="production",
            requested_by="E1063",
            approval_id="APR-0414",
            incident_id="INC-3403",
            reason="Pending approval test",
        )


def test_approval_mismatch_blocks_production_change(monkeypatch):
    setup_test_user(monkeypatch)

    import server.backend_tools as tools

    mock_granted_approval(
        monkeypatch,
        action="scale",
        service="checkout",
        incident_id="INC-3403",
    )

    with pytest.raises(PermissionError, match="Approval mismatch for action"):
        tools._validate_production_change(
            actor="E1063",
            action="restart",
            service="checkout",
            environment="production",
            incident_id="INC-3403",
            approval_id="APR-MOCK",
        )


def test_active_freeze_blocks_sev2_production_change(monkeypatch):
    setup_test_user(monkeypatch)

    import server.backend_tools as tools

    mock_granted_approval(
        monkeypatch,
        action="restart",
        service="inventory",
        incident_id="INC-3404",
    )

    with pytest.raises(PermissionError, match="active change freeze"):
        tools._validate_production_change(
            actor="E1063",
            action="restart",
            service="inventory",
            environment="production",
            incident_id="INC-3404",
            approval_id="APR-MOCK",
        )

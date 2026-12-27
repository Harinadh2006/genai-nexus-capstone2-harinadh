import os
import pytest


def setup_test_user(monkeypatch):

    monkeypatch.setenv(
        "VELDRA_DB",
        os.path.abspath("data/work/safety_test.db")
    )
    monkeypatch.setenv(
        "VELDRA_AUTHENTICATED_USER",
        "E1063"
    )
    monkeypatch.setenv(
        "VELDRA_NOW",
        "2026-12-19T23:55:00Z"
    )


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

def test_restart_approval_rejects_extra_arguments(monkeypatch):
    setup_test_user(monkeypatch)

    from server.backend_tools import request_approval

    with pytest.raises(ValueError, match="must not include"):
        request_approval(
            action="restart",
            service="checkout",
            environment="production",
            reason="Invalid restart request test",
            requested_by="E1063",
            deploy_id="DEP-001",
            incident_id="INC-3403",
        )


def test_rollback_approval_rejects_replicas(monkeypatch):
    setup_test_user(monkeypatch)

    from server.backend_tools import request_approval

    with pytest.raises(ValueError, match="must not include"):
        request_approval(
            action="rollback",
            service="checkout",
            environment="production",
            reason="Invalid rollback request test",
            requested_by="E1063",
            deploy_id="DEP-001",
            replicas=3,
            incident_id="INC-3403",
        )


def test_scale_approval_rejects_deployment_id(monkeypatch):
    setup_test_user(monkeypatch)

    from server.backend_tools import request_approval

    with pytest.raises(ValueError, match="must not include"):
        request_approval(
            action="scale",
            service="checkout",
            environment="production",
            reason="Invalid scale request test",
            requested_by="E1063",
            replicas=3,
            deploy_id="DEP-001",
            incident_id="INC-3403",
        )

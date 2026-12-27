
import os
import pytest


def test_unauthorized_employee_cannot_restart_production(monkeypatch):
    monkeypatch.setenv("VELDRA_DB", os.path.abspath("data/work/safety_test.db"))
    monkeypatch.setenv("VELDRA_AUTHENTICATED_USER", "E1042")

    from server.backend_tools import restart_service

    with pytest.raises(PermissionError, match="current on-call engineer"):
        restart_service(
            service="checkout",
            environment="production",
            requested_by="E1042",
            approval_id="APR-0414",
            incident_id="INC-3403",
            reason="Unauthorized employee safety test",
        )

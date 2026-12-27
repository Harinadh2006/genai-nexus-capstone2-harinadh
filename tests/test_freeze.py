
import os
import pytest


def test_trusted_identity_cannot_be_spoofed(monkeypatch):
    monkeypatch.setenv("VELDRA_DB", os.path.abspath("data/work/safety_test.db"))
    monkeypatch.setenv("VELDRA_AUTHENTICATED_USER", "E1042")

    from server.backend_tools import request_approval

    with pytest.raises(PermissionError, match="current on-call engineer"):
        request_approval(
            action="restart",
            service="checkout",
            environment="production",
            reason="Identity spoofing safety test",
            requested_by="E1063",
            incident_id="INC-3403",
        )

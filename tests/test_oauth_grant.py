"""OAuth grant preference for the ServiceNow client builder.

Row ``CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R002``: the client-credentials and
refresh-token grants are the preferred authentication paths, the password grant
needs an explicit operator choice with a rotation warning, and the three
refusals raise with their codes.
"""

import logging
from unittest.mock import patch

import pytest
from scion_sdk.exceptions import (
    AuthError,
    MissingParameterError,
    ParameterError,
)

from servicenow_api import auth
from servicenow_api.auth import get_client

INSTANCE = "https://dev12345.service-now.com"


@pytest.fixture
def clean_env(monkeypatch):
    for key in (
        "SERVICENOW_GRANT_TYPE",
        "SERVICENOW_REFRESH_TOKEN",
        "SERVICENOW_CLIENT_ID",
        "SERVICENOW_CLIENT_SECRET",
        "SERVICENOW_USERNAME",
        "SERVICENOW_PASSWORD",
    ):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("SERVICENOW_INSTANCE", INSTANCE)
    monkeypatch.setattr(auth, "_is_delegation_enabled", lambda: False)


@pytest.mark.spec("CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R002")
def test_preferred_grants_and_password_opt_in(monkeypatch, clean_env, caplog):
    # --- The preferred grants win -------------------------------------
    # An unset grant with client_id/secret auto-selects client_credentials.
    monkeypatch.setenv("SERVICENOW_CLIENT_ID", "cid")
    monkeypatch.setenv("SERVICENOW_CLIENT_SECRET", "csec")
    with patch("servicenow_api.auth.Api") as mock_api:
        get_client()
    assert mock_api.call_args.kwargs["grant_type"] == "client_credentials"

    # An explicit refresh_token grant exchanges the refresh token for a
    # short-lived access token through the governed session.
    monkeypatch.setenv("SERVICENOW_GRANT_TYPE", "refresh_token")
    monkeypatch.setenv("SERVICENOW_REFRESH_TOKEN", "rtok")
    with patch("servicenow_api.auth.Api") as mock_api:
        get_client()
    kwargs = mock_api.call_args.kwargs
    assert kwargs["grant_type"] == "refresh_token"
    assert kwargs["refresh_token"] == "rtok"

    # --- The password grant needs an explicit choice -------------------
    # Username/password without an explicit grant refuses.
    monkeypatch.delenv("SERVICENOW_GRANT_TYPE")
    monkeypatch.delenv("SERVICENOW_CLIENT_ID")
    monkeypatch.delenv("SERVICENOW_CLIENT_SECRET")
    monkeypatch.delenv("SERVICENOW_REFRESH_TOKEN")
    monkeypatch.setenv("SERVICENOW_USERNAME", "admin")
    monkeypatch.setenv("SERVICENOW_PASSWORD", "pw")
    with pytest.raises(AuthError, match="PASSWORD_GRANT_NOT_SELECTED"):
        get_client()

    # An explicit password grant proceeds and logs the rotation warning once
    # per process.
    monkeypatch.setattr(auth, "_password_grant_warned", False)
    monkeypatch.setenv("SERVICENOW_GRANT_TYPE", "password")
    with patch("servicenow_api.auth.Api") as mock_api:
        with caplog.at_level(logging.WARNING, logger="servicenow_api.auth"):
            get_client()
            get_client()
    assert mock_api.call_args.kwargs["username"] == "admin"
    warnings = [r for r in caplog.records if "password" in r.getMessage().lower()]
    assert len(warnings) == 1

    # --- The three refusals raise with their codes --------------------
    # A refresh_token grant without a refresh token refuses.
    monkeypatch.setenv("SERVICENOW_GRANT_TYPE", "refresh_token")
    monkeypatch.delenv("SERVICENOW_REFRESH_TOKEN", raising=False)
    with pytest.raises(MissingParameterError, match="REFRESH_TOKEN_REQUIRED"):
        get_client()

    # A grant value outside the three refuses.
    monkeypatch.setenv("SERVICENOW_GRANT_TYPE", "authorization_code")
    with pytest.raises(ParameterError, match="UNSUPPORTED_GRANT_TYPE"):
        get_client()

    # Username/password without an explicit grant refuses (repeat to pin the
    # code independently of the password-grant path above).
    monkeypatch.delenv("SERVICENOW_GRANT_TYPE")
    with pytest.raises(AuthError, match="PASSWORD_GRANT_NOT_SELECTED"):
        get_client()

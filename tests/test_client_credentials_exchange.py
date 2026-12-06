"""Exercise real client construction and Requests preparation with fake credentials."""

import base64
import json
import traceback
from unittest.mock import MagicMock
from urllib.parse import parse_qs

import pytest
import requests
from requests.sessions import Session
from scion_sdk.exceptions import AuthError

from servicenow_api.api_client import Api
from servicenow_api.auth import get_client

SECRET = "fake-secret+&=review"
TOKEN = "mock-review-token"
URL = "https://review.invalid"


@pytest.fixture
def transport(monkeypatch):
    session = Session()
    response = requests.Response()
    response.status_code = 200
    response._content = json.dumps({"access_token": TOKEN}).encode()
    response.url = URL + "/oauth_token.do"
    send = MagicMock(return_value=response)
    monkeypatch.setattr(session, "send", send)
    monkeypatch.setattr(requests, "Session", lambda: session)
    return response, send


def client(**kwargs):
    return Api(
        url=URL,
        client_id="fake-client",
        client_secret=SECRET,
        grant_type="client_credentials",
        tls_profile=MagicMock(),
        **kwargs,
    )


def test_exchange_success(transport, capsys, caplog):
    _, send = transport
    api = client(username="ignored-user", password="ignored-password")
    prepared = send.call_args.args[0]
    assert prepared.method == "POST"
    assert prepared.url == URL + "/oauth_token.do"
    assert prepared.headers["Content-Type"] == "application/x-www-form-urlencoded"
    assert parse_qs(prepared.body) == {
        "grant_type": ["client_credentials"],
        "client_id": ["fake-client"],
        "client_secret": [SECRET],
    }
    assert send.call_args.kwargs["timeout"] == 30
    api.tls_profile.configure_requests_session.assert_called_once_with(api._session)
    captured = capsys.readouterr()
    assert SECRET not in captured.err + captured.out + caplog.text
    assert TOKEN not in captured.err + captured.out + caplog.text
    assert api.headers["Authorization"] == f"Bearer {TOKEN}"


@pytest.mark.parametrize("status", [400, 401, 403, 500])
def test_http_failure_rejected_even_with_token(transport, status):
    response, _ = transport
    response.status_code = status
    with pytest.raises(requests.HTTPError):
        client()


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"access_token": None},
        {"access_token": ""},
        {"access_token": " "},
        {"access_token": 42},
        {"access_token": []},
        [],
        None,
    ],
)
def test_invalid_token_response(transport, payload):
    response, _ = transport
    response._content = json.dumps(payload).encode()
    with pytest.raises(ValueError, match="OAuth"):
        client()


def test_malformed_json(transport):
    response, _ = transport
    response._content = b"not JSON"
    with pytest.raises(ValueError):
        client()


@pytest.mark.parametrize("failure", [requests.Timeout, requests.ConnectionError])
def test_transport_errors_do_not_leak(transport, failure, capsys, caplog):
    _, send = transport
    send.side_effect = failure(SECRET)
    with pytest.raises(failure) as caught:
        client()
    output = capsys.readouterr()
    rendered = "".join(traceback.format_exception(caught.value))
    assert SECRET not in rendered + output.err + output.out + caplog.text


def test_response_error_does_not_leak(transport, capsys, caplog):
    response, _ = transport
    response._content = json.dumps(
        {"error": "invalid_client", "client_secret": SECRET, "refresh_token": TOKEN}
    ).encode()
    with pytest.raises(Exception):
        client()
    output = capsys.readouterr()
    for value in (SECRET, TOKEN):
        assert value not in output.err + output.out + caplog.text


def test_redirects_disabled(transport):
    _, send = transport
    client()
    assert send.call_args.kwargs["allow_redirects"] is False


def test_explicit_token_wins(transport):
    _, send = transport
    api = client(token="mock-explicit-token")
    assert api.headers["Authorization"] == "Bearer mock-explicit-token"
    send.assert_not_called()


def test_password_grant_unchanged(transport):
    _, send = transport
    api = Api(
        url=URL,
        username="fake-user",
        password="fake-password",
        client_id="fake-client",
        client_secret=SECRET,
        tls_profile=MagicMock(),
    )
    data = parse_qs(send.call_args.args[0].body)
    assert data["grant_type"] == ["password"]
    assert data["username"] == ["fake-user"]
    assert data["password"] == ["fake-password"]
    assert api.headers["Authorization"] == f"Bearer {TOKEN}"


def test_basic_unchanged(transport):
    _, send = transport
    api = Api(
        url=URL, username="fake-user", password="fake-password", tls_profile=MagicMock()
    )
    assert (
        api.headers["Authorization"]
        == "Basic " + base64.b64encode(b"fake-user:fake-password").decode()
    )
    send.assert_not_called()


@pytest.fixture
def config(monkeypatch):
    settings = {
        "SERVICENOW_INSTANCE": URL,
        "SERVICENOW_GRANT_TYPE": "client_credentials",
        "SERVICENOW_CLIENT_ID": "fake-client",
        "SERVICENOW_CLIENT_SECRET": SECRET,
        "SERVICENOW_USERNAME": "fake-user",
        "SERVICENOW_PASSWORD": "fake-password",
    }
    monkeypatch.setattr(
        "servicenow_api.auth.setting",
        lambda key, default=None: settings.get(key, default),
    )
    monkeypatch.setattr("servicenow_api.auth._is_delegation_enabled", lambda: False)
    return settings


def test_config_client_credentials_over_password(transport, config):
    _, send = transport
    get_client(tls_profile=MagicMock())
    assert "username" not in parse_qs(send.call_args.args[0].body)


@pytest.mark.parametrize(
    "missing", ["SERVICENOW_CLIENT_ID", "SERVICENOW_CLIENT_SECRET"]
)
def test_explicit_grant_missing_credentials_fails_closed(transport, config, missing):
    config.pop(missing)
    with pytest.raises(ValueError):
        get_client(tls_profile=MagicMock())
    transport[1].assert_not_called()


def test_delegation_takes_precedence(transport, config, monkeypatch):
    from scion_sdk.auth import delegation
    from scion_sdk.auth.tokens import AccessToken

    monkeypatch.setattr("servicenow_api.auth._is_delegation_enabled", lambda: True)
    monkeypatch.setattr(delegation, "current_user_token", lambda: "subject-token")
    monkeypatch.setattr(
        delegation,
        "exchange_token",
        lambda *a, **kw: AccessToken(  # noqa: V107
            value="fake-delegated", ttl_seconds=300, expires_at=0
        ),
    )
    api = get_client(tls_profile=MagicMock())
    assert api.headers["Authorization"] == "Bearer fake-delegated"
    transport[1].assert_not_called()


def test_delegation_failure_does_not_fallback(transport, config, monkeypatch):
    from scion_sdk.auth import delegation

    monkeypatch.setattr("servicenow_api.auth._is_delegation_enabled", lambda: True)
    monkeypatch.setattr(delegation, "current_user_token", lambda: "subject-token")

    def failure(*a, **kw):  # noqa: V107
        raise RuntimeError("fake delegation failure")

    monkeypatch.setattr(delegation, "exchange_token", failure)
    with pytest.raises(RuntimeError):
        get_client(tls_profile=MagicMock())
    transport[1].assert_not_called()


@pytest.mark.parametrize("status", [301, 302, 307, 308])
def test_redirect_response_rejected(transport, status):
    transport[0].status_code = status
    with pytest.raises(requests.HTTPError):
        client()


@pytest.mark.parametrize("missing", ["client_id", "client_secret"])
def test_direct_incomplete_grant_does_not_fallback(transport, missing):
    kwargs = dict(
        url=URL,
        username="fake-user",
        password="fake-password",
        client_id="fake-client",
        client_secret=SECRET,
        grant_type="client_credentials",
        tls_profile=MagicMock(),
    )
    kwargs[missing] = None
    with pytest.raises(ValueError):
        Api(**kwargs)
    transport[1].assert_not_called()


@pytest.mark.parametrize("oauth", [False, True])
def test_config_default_grant_selection(transport, config, oauth):
    # The OAuth grant preference (CONN-SERVICENOW-API-CONNECTOR-IDENTITY-R002)
    # changes the unset-grant default: with client credentials the preferred
    # client_credentials grant is selected automatically; username/password
    # without an explicit grant is refused (the password grant is a long-lived
    # credential and needs an explicit choice).
    config.pop("SERVICENOW_GRANT_TYPE")
    if not oauth:
        config.pop("SERVICENOW_CLIENT_ID")
        config.pop("SERVICENOW_CLIENT_SECRET")
    if oauth:
        get_client(tls_profile=MagicMock())
        body = parse_qs(transport[1].call_args.args[0].body)
        assert body["grant_type"] == ["client_credentials"]
        assert "username" not in body
    else:
        with pytest.raises(AuthError, match="PASSWORD_GRANT_NOT_SELECTED"):
            get_client(tls_profile=MagicMock())
        transport[1].assert_not_called()


def test_http_error_body_is_not_exposed(transport, capsys, caplog):
    response, _ = transport
    response.status_code = 401
    response._content = json.dumps({"error": SECRET, "refresh_token": TOKEN}).encode()
    with pytest.raises(requests.HTTPError) as caught:
        client()
    captured = capsys.readouterr()
    output = (
        "".join(traceback.format_exception(caught.value)) + captured.err + caplog.text
    )
    assert SECRET not in output
    assert TOKEN not in output

"""The Knowledge Management list replies wrap the articles in an object."""

import json

import pytest
import requests
from requests.adapters import HTTPAdapter
from requests.sessions import Session

from servicenow_api.api_client import Api

REPLY = {
    "result": {
        "meta": {"count": 2, "start": 0, "end": 2, "status": {"code": 200}},
        "articles": [
            {"id": "a1", "number": "KB0001", "title": "Reset a password", "score": 1.5},
            {"id": "a2", "number": "KB0002", "title": "Join the VPN", "score": 0.5},
        ],
    }
}


class _Transport(HTTPAdapter):
    """Answers every request with the documented reply; no network."""

    def __init__(self) -> None:
        super().__init__()
        self.urls: list[str] = []

    def send(self, request, **kwargs):
        self.urls.append(request.url)
        reply = requests.Response()
        reply.status_code = 200
        reply._content = json.dumps(REPLY).encode()
        reply.headers["Content-Type"] = "application/json"
        reply.url = request.url
        return reply


@pytest.fixture
def client_and_transport():
    client = Api(url="https://instance.example", token="t")
    transport = _Transport()
    # The suite swaps requests.Session for a mock; this test uses the real one.
    client._session = Session()
    client._session.mount("https://", transport)
    return client, transport


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("get_knowledge_articles", "/sn_km_api/knowledge/articles"),
        ("get_featured_knowledge_article", "/sn_km_api/knowledge/articles/featured"),
        (
            "get_most_viewed_knowledge_articles",
            "/sn_km_api/knowledge/articles/most_viewed",
        ),
    ],
)
def test_list_replies_parse_the_articles_of_the_result_object(
    client_and_transport, method, path
):
    client, transport = client_and_transport
    response = getattr(client, method)()
    assert [a.number for a in response.result] == ["KB0001", "KB0002"]
    assert path in transport.urls[0]

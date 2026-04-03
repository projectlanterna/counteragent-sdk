"""CounterAgent API client."""

import httpx
from dataclasses import dataclass
from typing import Optional


BASE_URL = "https://api.counteragent.io/v1"
AUTH_URL = "https://auth.counteragent.io/oauth/token"


@dataclass
class DetectionResult:
    is_agent: bool
    confidence: float
    agent_name: Optional[str] = None
    agent_category: Optional[str] = None
    fingerprints: Optional[dict] = None


@dataclass
class Signature:
    fingerprint: str
    type: str
    agent_name: Optional[str] = None
    first_seen: Optional[str] = None
    confidence: float = 0.0


@dataclass
class Agent:
    name: str
    category: str
    fingerprints: Optional[dict] = None
    first_seen: Optional[str] = None
    description: Optional[str] = None


class Client:
    """CounterAgent API client.

    Args:
        api_key: API key for authentication (ca_live_... or ca_test_...)
        client_id: OAuth2 client ID (alternative to api_key)
        client_secret: OAuth2 client secret
        token_url: OAuth2 token endpoint (default: auth.counteragent.io)
        base_url: API base URL (default: api.counteragent.io/v1)
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        client_id: Optional[str] = None,
        client_secret: Optional[str] = None,
        token_url: str = AUTH_URL,
        base_url: str = BASE_URL,
    ):
        self.base_url = base_url
        self._api_key = api_key
        self._client_id = client_id
        self._client_secret = client_secret
        self._token_url = token_url
        self._access_token: Optional[str] = None
        self._http = httpx.Client(
            base_url=base_url,
            timeout=30.0,
            headers=self._auth_headers(),
        )

    def _auth_headers(self) -> dict:
        if self._api_key:
            return {"Authorization": f"Bearer {self._api_key}"}
        return {}

    def detect(
        self,
        user_agent: Optional[str] = None,
        ja4: Optional[str] = None,
        ja4h: Optional[str] = None,
        headers: Optional[dict] = None,
    ) -> DetectionResult:
        """Detect if a request originates from an AI agent."""
        payload = {}
        if user_agent:
            payload["user_agent"] = user_agent
        if ja4:
            payload["ja4"] = ja4
        if ja4h:
            payload["ja4h"] = ja4h
        if headers:
            payload["headers"] = headers

        resp = self._http.post("/detect", json=payload)
        resp.raise_for_status()
        data = resp.json()
        return DetectionResult(**data)

    def lookup(
        self,
        ja4: Optional[str] = None,
        ja4s: Optional[str] = None,
        ja4h: Optional[str] = None,
    ) -> list[Signature]:
        """Look up a JA4/JA4S/JA4H fingerprint."""
        params = {}
        if ja4:
            params["ja4"] = ja4
        if ja4s:
            params["ja4s"] = ja4s
        if ja4h:
            params["ja4h"] = ja4h

        resp = self._http.get("/fingerprint/lookup", params=params)
        resp.raise_for_status()
        return [Signature(**s) for s in resp.json()]

    def agents(
        self,
        category: Optional[str] = None,
        page: int = 1,
        limit: int = 50,
    ) -> list[Agent]:
        """List known AI agent frameworks."""
        params = {"page": page, "limit": limit}
        if category:
            params["category"] = category

        resp = self._http.get("/agents", params=params)
        resp.raise_for_status()
        data = resp.json()
        return [Agent(**a) for a in data.get("agents", [])]

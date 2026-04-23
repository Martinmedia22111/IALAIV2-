"""Shared auth + HTTP client for YouTube Data v3 and YouTube Analytics v2.

Uses google.auth.transport.requests.AuthorizedSession (backed by `requests`)
rather than google-api-python-client (backed by `httplib2`). Both call the
same REST endpoints; AuthorizedSession works more reliably behind egress
proxies that misbehave with httplib2's connection reuse.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv
from google.auth.transport.requests import AuthorizedSession, Request
from google.oauth2.credentials import Credentials

TOKEN_URI = "https://oauth2.googleapis.com/token"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
    "https://www.googleapis.com/auth/yt-analytics-monetary.readonly",
]

YOUTUBE_BASE = "https://youtube.googleapis.com/youtube/v3"
ANALYTICS_BASE = "https://youtubeanalytics.googleapis.com/v2"

REPO_ROOT = Path(__file__).resolve().parent.parent


class YouTubeAPIError(RuntimeError):
    pass


@dataclass(frozen=True)
class YouTubeContext:
    channel_id: str
    session: AuthorizedSession

    def youtube_get(self, path: str, **params: Any) -> dict:
        return _get(self.session, f"{YOUTUBE_BASE}/{path.lstrip('/')}", params)

    def analytics_get(self, path: str, **params: Any) -> dict:
        return _get(self.session, f"{ANALYTICS_BASE}/{path.lstrip('/')}", params)


def _get(session: AuthorizedSession, url: str, params: dict[str, Any]) -> dict:
    clean = {k: v for k, v in params.items() if v is not None}
    try:
        response = session.get(url, params=clean, timeout=30)
    except requests.RequestException as exc:
        raise YouTubeAPIError(f"network error calling {url}: {exc}") from exc
    if response.status_code >= 400:
        raise YouTubeAPIError(
            f"{response.status_code} {response.reason} on {url}\n"
            f"params={clean}\nbody={response.text[:500]}"
        )
    return response.json()


def _load_env() -> dict[str, str]:
    load_dotenv(REPO_ROOT / ".env")
    missing = [
        name
        for name in (
            "YOUTUBE_CLIENT_ID",
            "YOUTUBE_CLIENT_SECRET",
            "YOUTUBE_REFRESH_TOKEN",
            "YOUTUBE_CHANNEL_ID",
        )
        if not os.getenv(name)
    ]
    if missing:
        raise RuntimeError(
            f"Missing env vars: {', '.join(missing)}. Check .env at repo root."
        )
    return {
        "client_id": os.environ["YOUTUBE_CLIENT_ID"],
        "client_secret": os.environ["YOUTUBE_CLIENT_SECRET"],
        "refresh_token": os.environ["YOUTUBE_REFRESH_TOKEN"],
        "channel_id": os.environ["YOUTUBE_CHANNEL_ID"],
    }


def get_context() -> YouTubeContext:
    env = _load_env()
    creds = Credentials(
        token=None,
        refresh_token=env["refresh_token"],
        token_uri=TOKEN_URI,
        client_id=env["client_id"],
        client_secret=env["client_secret"],
        scopes=SCOPES,
    )
    creds.refresh(Request())
    session = AuthorizedSession(creds)
    return YouTubeContext(channel_id=env["channel_id"], session=session)

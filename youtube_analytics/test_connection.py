"""Smoke test: confirms OAuth refresh works, YouTube Data and Analytics APIs respond.

Run:
    python -m youtube_analytics.test_connection
"""

from __future__ import annotations

import sys
from datetime import date, timedelta

from youtube_analytics.client import get_context


def main() -> int:
    ctx = get_context()

    channel_response = ctx.youtube_get(
        "channels", part="snippet,statistics", mine="true"
    )
    items = channel_response.get("items", [])
    if not items:
        print("channels.list(mine=true) returned no items. OAuth scopes wrong?")
        return 1

    ch = items[0]
    snippet = ch.get("snippet", {})
    stats = ch.get("statistics", {})
    print("=== channels.list(mine=true) ===")
    print(f"  id:              {ch.get('id')}")
    print(f"  title:           {snippet.get('title')}")
    print(f"  custom_url:      {snippet.get('customUrl')}")
    print(f"  country:         {snippet.get('country')}")
    print(f"  published_at:    {snippet.get('publishedAt')}")
    print(f"  subscribers:     {stats.get('subscriberCount')}")
    print(f"  videos:          {stats.get('videoCount')}")
    print(f"  views_total:     {stats.get('viewCount')}")

    if ch.get("id") != ctx.channel_id:
        print(
            f"\nWARN: .env YOUTUBE_CHANNEL_ID={ctx.channel_id} does not match "
            f"authenticated channel id={ch.get('id')}"
        )

    end = date.today() - timedelta(days=1)
    start = end - timedelta(days=6)
    report = ctx.analytics_get(
        "reports",
        ids=f"channel=={ctx.channel_id}",
        startDate=start.isoformat(),
        endDate=end.isoformat(),
        metrics="views,estimatedMinutesWatched",
    )
    print(f"\n=== reports.query {start} -> {end} (7 days ending yesterday) ===")
    headers = [h["name"] for h in report.get("columnHeaders", [])]
    rows = report.get("rows", [])
    print(f"  columns: {headers}")
    print(f"  rows:    {rows}")

    if not rows:
        print(
            "\nNo rows. Channel had zero views in window, "
            "or yt-analytics.readonly scope is not active."
        )
        return 2

    totals = [sum(r[i] for r in rows) for i in range(len(headers))]
    print(f"  totals:  {dict(zip(headers, totals))}")

    print("\nOK: OAuth refresh, Data API v3, Analytics API v2 all respond.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

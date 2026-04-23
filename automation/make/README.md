# Make.com automation — Competitor Radar

Scenario 1 of 2 on the Make Free plan (1000 ops/month, 2 active scenarios).

## What it does

Every day at 09:00 Europe/Amsterdam:

1. Reads the `Competitors` tab of the YouTube Radar spreadsheet.
2. For each channel, fetches the public YouTube RSS feed
   (`https://www.youtube.com/feeds/videos.xml?channel_id=<id>`).
3. Keeps only items newer than `now - 24h` (handled by the RSS module's
   built-in `filterDateFrom`, so no extra Filter module and no wasted ops).
4. Appends one row per fresh video to the `Feed` tab.

No YouTube Data API, no OAuth on the competitor channels — RSS is public and
quota-free. Expected cost: ~15-20 ops per run at 15 channels, ~500/month.

## Files

- `competitor-radar.blueprint.json` — importable scenario blueprint, validated
  against Make's blueprint schema.
- `competitor-radar.scheduling.json` — scheduling config applied after import
  (Make stores scheduling outside the blueprint body).

## Google Sheet setup (do first)

Create a spreadsheet named `YouTube Radar` with two tabs:

**Tab `Competitors`** — header row `A1:C1`:

| Channel Name | Channel ID | Category |
|--------------|------------|----------|

**Tab `Feed`** — header row `A1:F1`:

| Date | Channel | Title | URL | Thumbnail | Description |
|------|---------|-------|-----|-----------|-------------|

Header text matters: the blueprint references `Channel ID` and `Channel Name`
by their header labels.

## Import steps

1. Make → Scenarios → **Create a new scenario** → **⋯** → **Import blueprint**.
2. Upload `competitor-radar.blueprint.json`.
3. Make will flag the three placeholders:
   - Two Google Sheets modules: map them to your Google connection (create one
     if needed — minimal scopes: Sheets + Drive read).
   - Both sheet modules have `spreadsheetId = __REPLACE_WITH_SPREADSHEET_ID__`.
     Replace with your real spreadsheet ID (the string between `/d/` and `/edit`
     in the Sheet URL).
4. Open each Sheets module, pick the correct sheet (`Competitors` / `Feed`)
   from the dropdown to refresh the column mapping.
5. Open scenario **Scheduling** → set to **Every day at 09:00** (or apply
   `competitor-radar.scheduling.json`).
6. Turn the scenario **ON**.

## First-run checklist

- Run once manually with `Run once`. Check the `Feed` tab for new rows.
- If the `Feed` is empty, the 24h filter is doing its job — try temporarily
  widening `filterDateFrom` to `{{addDays(now; -7)}}` and re-run.
- Watch ops usage in Make → Organization. Target is <600/month.

## Known trade-offs

- YouTube RSS returns at most ~15 most recent items per channel. For a busy
  channel that publishes >15 videos in 24h, older items may be dropped. Not a
  real risk for typical competitor tracking.
- `pubDate` on Shorts and Premieres can drift a few minutes; the 24h window is
  forgiving enough.
- The Make Free plan schedules are best-effort. If a run is skipped, the next
  run still covers only the last 24h — one day of feed data can be missed.
  If this becomes an issue, switch `filterDateFrom` to a Data Store cursor.

## Next

Scenario 2 — **Research Hub** (on-demand, Claude-triggered, Router into three
branches: channel profile / video details + comments / weekly snapshot). Build
after Radar has run cleanly for a couple of days.

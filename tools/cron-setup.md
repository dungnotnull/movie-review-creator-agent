# Cron Setup — knowledge_updater.py

**Last Updated:** 2026-06-06

## Purpose

Automated weekly crawl that fetches latest film criticism papers, industry reports, and critical framework updates for the `movie-review-creator` skill. Results are appended to `SECOND-KNOWLEDGE-BRAIN.md`.

## Schedule

Recommended: **Every Sunday at 02:00** (system timezone)

## Setup

### Linux / macOS

```bash
crontab -e
```

Add the following line:

```cron
0 2 * * 0 cd /path/to/movie-review-creator && python tools/knowledge_updater.py --limit 10 >> tools/knowledge_updater.log 2>&1
```

### Windows (Task Scheduler)

1. Open **Task Scheduler**
2. Create Basic Task → Name: `movie-review-creator-knowledge-updater`
3. Trigger: **Weekly**, Sunday at 2:00 AM
4. Action: **Start a program**
   - Program: `python`
   - Arguments: `tools\knowledge_updater.py --limit 10`
   - Start in: `D:\movie-review-creator-skill`

Or use a `.bat` file:

```batch
@echo off
cd /d D:\movie-review-creator-skill
python tools\knowledge_updater.py --limit 10 >> tools\knowledge_updater.log 2>&1
```

### Verify the cron is running

```bash
# On Linux/macOS — check the log after the scheduled time
tail -f tools/knowledge_updater.log

# Run manually to test
python tools/knowledge_updater.py --dry-run
```

## Logging

All output is appended to `tools/knowledge_updater.log` (created automatically on first run). Check this file after each scheduled crawl to confirm new entries were added.

## Troubleshooting

| Problem | Likely Cause | Fix |
|---------|-------------|-----|
| No new entries | Dedup hash store blocks repeats | Delete `.knowledge_hashes.json` and re-run |
| crawl4ai fails | Missing Playwright browsers | `playwright install chromium` |
| feedparser fails | Network unreachable | Check internet connection at scheduled time |
| "No module named X" | Dependencies not installed | `pip install crawl4ai httpx feedparser` |

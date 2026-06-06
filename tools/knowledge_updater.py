"""
knowledge_updater.py — movie-review-creator
Crawls academic and industry sources for film criticism, cinematography analysis,
and review generation research. Appends new entries to SECOND-KNOWLEDGE-BRAIN.md.

Schedule: Weekly cron (e.g., every Sunday at 02:00)
Usage: python knowledge_updater.py [--dry-run] [--limit N]
"""

import hashlib
import json
import re
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

# ── Optional imports (install with: pip install crawl4ai httpx feedparser) ──────
try:
    import httpx
    HAS_HTTPX = True
except ImportError:
    HAS_HTTPX = False
    print("[WARN] httpx not installed — RSS feed crawling disabled. pip install httpx")

try:
    import feedparser
    HAS_FEEDPARSER = True
except ImportError:
    HAS_FEEDPARSER = False
    print("[WARN] feedparser not installed — RSS feed parsing disabled. pip install feedparser")

try:
    from crawl4ai import AsyncWebCrawler
    HAS_CRAWL4AI = True
except ImportError:
    HAS_CRAWL4AI = False
    print("[WARN] crawl4ai not installed — web crawling disabled. pip install crawl4ai")


# ── Configuration ────────────────────────────────────────────────────────────────

BRAIN_PATH = Path(__file__).parent.parent / "SECOND-KNOWLEDGE-BRAIN.md"
DEDUP_STORE = Path(__file__).parent / ".knowledge_hashes.json"

DOMAIN_KEYWORDS = [
    "film criticism", "movie review", "cinematography analysis", "narrative structure film",
    "film score analysis", "auteur theory", "mise-en-scène", "film genre classification",
    "sentiment analysis movie review", "voiceover script generation", "scene recognition video",
    "film review NLP", "automated review generation", "visual storytelling film",
    "aspect-based sentiment film",
]

RELEVANCE_THRESHOLD = 0.55  # Score in [0,1] — entries below this threshold are skipped

ARXIV_SOURCES = [
    {
        "url": "https://arxiv.org/search/?query=film+analysis+deep+learning&searchtype=all&start=0",
        "category": "ArXiv — Film Analysis & Deep Learning",
    },
    {
        "url": "https://arxiv.org/search/?query=movie+review+generation+NLP&searchtype=all&start=0",
        "category": "ArXiv — Movie Review NLP",
    },
    {
        "url": "https://arxiv.org/search/?query=scene+recognition+video+understanding&searchtype=all&start=0",
        "category": "ArXiv — Scene Recognition",
    },
    {
        "url": "https://arxiv.org/search/?query=voiceover+script+text+to+speech&searchtype=all&start=0",
        "category": "ArXiv — Voiceover & TTS",
    },
]

RSS_SOURCES = [
    {
        "url": "https://www.rogerebert.com/feed",
        "source_name": "RogerEbert.com",
        "type": "review",
    },
    {
        "url": "https://www.indiewire.com/feed",
        "source_name": "IndieWire",
        "type": "industry",
    },
    {
        "url": "https://variety.com/feed/",
        "source_name": "Variety",
        "type": "industry",
    },
]


# ── Utility Functions ────────────────────────────────────────────────────────────

def load_hashes() -> set:
    """Load previously seen entry hashes to prevent duplicates."""
    if DEDUP_STORE.exists():
        with open(DEDUP_STORE, "r", encoding="utf-8") as f:
            return set(json.load(f))
    return set()


def save_hashes(hashes: set) -> None:
    with open(DEDUP_STORE, "w", encoding="utf-8") as f:
        json.dump(list(hashes), f, indent=2)


def make_hash(url: str) -> str:
    return hashlib.sha256(url.strip().encode()).hexdigest()[:16]


def relevance_score(text: str, keywords: list[str]) -> float:
    """Simple keyword overlap score — fraction of keywords found in text."""
    text_lower = text.lower()
    hits = sum(1 for kw in keywords if kw.lower() in text_lower)
    return hits / len(keywords)


def format_brain_entry(
    title: str,
    authors: str,
    year: str,
    venue: str,
    url: str,
    abstract: str,
    entry_type: str = "paper",
) -> str:
    """Format a new entry for appending to SECOND-KNOWLEDGE-BRAIN.md."""
    today = datetime.now().strftime("%Y-%m-%d")
    snippet = (abstract[:200] + "...") if len(abstract) > 200 else abstract
    return (
        f"| {title} | {authors} | {year} | {venue} | {url} | {snippet} |\n"
    )


def format_log_entry(count: int, source: str) -> str:
    today = datetime.now().strftime("%Y-%m-%d")
    return f"| {today} | {source} | {count} entries added | Automated crawl |\n"


def append_to_brain(entries: list[str], log_entry: str) -> None:
    """Append new knowledge entries and update the log in SECOND-KNOWLEDGE-BRAIN.md."""
    if not entries:
        return

    brain_text = BRAIN_PATH.read_text(encoding="utf-8")

    # Insert entries before the Knowledge Update Log section
    table_header = "| Title | Authors | Year | Venue | URL/DOI | Relevance |\n|-------|---------|------|-------|---------|-----------|"
    if table_header in brain_text:
        insert_point = brain_text.rfind("\n", 0, brain_text.index(table_header) + len(table_header)) + 1
        new_rows = "".join(entries)
        brain_text = brain_text[:insert_point] + new_rows + brain_text[insert_point:]
    else:
        brain_text += "\n\n## Auto-Crawled Entries\n\n" + "".join(entries)

    # Append to Knowledge Update Log
    log_marker = "## Knowledge Update Log"
    if log_marker in brain_text:
        log_section_end = brain_text.rindex("\n", 0, len(brain_text)) + 1
        brain_text += log_entry
    else:
        brain_text += f"\n\n{log_marker}\n\n| Date | Source | Entries Added | Notes |\n|------|--------|--------------|-------|\n{log_entry}"

    BRAIN_PATH.write_text(brain_text, encoding="utf-8")
    print(f"[OK] Appended {len(entries)} entries to SECOND-KNOWLEDGE-BRAIN.md")


# ── ArXiv Crawler ────────────────────────────────────────────────────────────────

def parse_arxiv_results(html: str, seen_hashes: set, dry_run: bool) -> tuple[list[str], list[str]]:
    """Extract paper entries from ArXiv search result HTML."""
    entries = []
    new_hashes = []

    # Pattern: extract paper titles, authors, abstracts from ArXiv HTML
    paper_pattern = re.compile(
        r'<p class="title[^"]*"[^>]*>(.*?)</p>.*?'
        r'<p class="authors[^"]*"[^>]*>(.*?)</p>.*?'
        r'<span class="abstract-short[^"]*"[^>]*>(.*?)</span>',
        re.DOTALL,
    )
    link_pattern = re.compile(r'href="/abs/(\d{4}\.\d{4,5})"')

    papers = paper_pattern.findall(html)
    links = link_pattern.findall(html)

    for i, (title_raw, authors_raw, abstract_raw) in enumerate(papers[:10]):
        title = re.sub(r"<[^>]+>", "", title_raw).strip()
        authors = re.sub(r"<[^>]+>", "", authors_raw).strip()[:80] + "..."
        abstract = re.sub(r"<[^>]+>", "", abstract_raw).strip()

        arxiv_id = links[i] if i < len(links) else "unknown"
        url = f"https://arxiv.org/abs/{arxiv_id}"
        url_hash = make_hash(url)

        if url_hash in seen_hashes:
            continue

        score = relevance_score(title + " " + abstract, DOMAIN_KEYWORDS)
        if score < RELEVANCE_THRESHOLD:
            print(f"[SKIP] Low relevance ({score:.2f}): {title[:60]}...")
            continue

        year = arxiv_id[:4] if arxiv_id != "unknown" else datetime.now().strftime("%Y")
        entry = format_brain_entry(title, authors, year, "ArXiv", url, abstract)

        if not dry_run:
            entries.append(entry)
            new_hashes.append(url_hash)
            print(f"[ADD] {title[:60]}... (score: {score:.2f})")
        else:
            print(f"[DRY-RUN] Would add: {title[:60]}... (score: {score:.2f})")

    return entries, new_hashes


async def crawl_arxiv(source: dict, seen_hashes: set, dry_run: bool) -> tuple[list[str], list[str]]:
    """Crawl an ArXiv search URL and extract paper entries."""
    if not HAS_CRAWL4AI:
        print(f"[SKIP] crawl4ai not available — skipping {source['url']}")
        return [], []

    print(f"\n[CRAWL] {source['category']}")
    try:
        async with AsyncWebCrawler(verbose=False) as crawler:
            result = await crawler.arun(url=source["url"])
            if result.success:
                return parse_arxiv_results(result.html, seen_hashes, dry_run)
            else:
                print(f"[ERROR] Crawl failed for {source['url']}: {result.error_message}")
                return [], []
    except Exception as e:
        print(f"[ERROR] Exception crawling {source['url']}: {e}")
        return [], []


# ── RSS Feed Crawler ──────────────────────────────────────────────────────────────

def crawl_rss_feed(source: dict, seen_hashes: set, dry_run: bool) -> tuple[list[str], list[str]]:
    """Crawl an RSS feed and extract review/industry entries."""
    if not HAS_FEEDPARSER:
        print(f"[SKIP] feedparser not available — skipping {source['url']}")
        return [], []

    print(f"\n[RSS] {source['source_name']}")
    entries = []
    new_hashes = []

    try:
        feed = feedparser.parse(source["url"])
        for entry in feed.entries[:15]:
            title = entry.get("title", "No title")
            url = entry.get("link", "")
            summary = entry.get("summary", "")
            published = entry.get("published", "")

            url_hash = make_hash(url)
            if url_hash in seen_hashes or not url:
                continue

            score = relevance_score(title + " " + summary, DOMAIN_KEYWORDS)
            if score < RELEVANCE_THRESHOLD:
                # For review sites, lower threshold — industry content still valuable
                if source["type"] == "review" and score < 0.1:
                    continue
                elif source["type"] != "review":
                    continue

            year = published[:4] if published else datetime.now().strftime("%Y")
            brain_entry = format_brain_entry(
                title,
                source["source_name"],
                year,
                source["source_name"],
                url,
                summary,
                entry_type="article",
            )

            if not dry_run:
                entries.append(brain_entry)
                new_hashes.append(url_hash)
                print(f"[ADD] {title[:60]}...")
            else:
                print(f"[DRY-RUN] Would add: {title[:60]}...")

    except Exception as e:
        print(f"[ERROR] RSS feed error for {source['url']}: {e}")

    return entries, new_hashes


# ── Main Orchestrator ────────────────────────────────────────────────────────────

async def run_updater(dry_run: bool = False, limit: Optional[int] = None) -> None:
    """Main entry point — crawl all sources and update knowledge brain."""
    print("=" * 60)
    print("movie-review-creator: SECOND-KNOWLEDGE-BRAIN Updater")
    print(f"Mode: {'DRY RUN' if dry_run else 'LIVE'} | Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)

    seen_hashes = load_hashes()
    all_entries = []
    all_new_hashes = []
    source_counts = {}

    # Crawl ArXiv sources
    for source in ARXIV_SOURCES:
        entries, hashes = await crawl_arxiv(source, seen_hashes, dry_run)
        if entries:
            all_entries.extend(entries)
            all_new_hashes.extend(hashes)
            source_counts[source["category"]] = len(entries)
        time.sleep(1)  # polite crawl delay

    # Crawl RSS feeds
    for source in RSS_SOURCES:
        entries, hashes = crawl_rss_feed(source, seen_hashes, dry_run)
        if entries:
            all_entries.extend(entries)
            all_new_hashes.extend(hashes)
            source_counts[source["source_name"]] = len(entries)

    # Apply limit if specified
    if limit and len(all_entries) > limit:
        all_entries = all_entries[:limit]
        all_new_hashes = all_new_hashes[:limit]

    # Write results
    print(f"\n{'─'*60}")
    print(f"Total new entries: {len(all_entries)}")
    for source, count in source_counts.items():
        print(f"  {source}: {count} entries")

    if not dry_run and all_entries:
        log = format_log_entry(len(all_entries), ", ".join(source_counts.keys()))
        append_to_brain(all_entries, log)
        seen_hashes.update(all_new_hashes)
        save_hashes(seen_hashes)
        print("[DONE] SECOND-KNOWLEDGE-BRAIN.md updated successfully.")
    elif dry_run:
        print("[DRY-RUN] No files written. Re-run without --dry-run to apply.")
    else:
        print("[INFO] No new entries found — knowledge brain is up to date.")


# ── Entry Point ───────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse
    import asyncio

    parser = argparse.ArgumentParser(description="Update movie-review-creator knowledge brain")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    parser.add_argument("--limit", type=int, default=None, help="Max entries to add per run")
    args = parser.parse_args()

    asyncio.run(run_updater(dry_run=args.dry_run, limit=args.limit))

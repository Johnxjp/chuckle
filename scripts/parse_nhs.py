"""CLI entry point for parsing scraped NHS HTML into markdown.

A separate job from the crawler: it reads `scraped_content`, extracts a title
and markdown body from each article, and writes them to `parsed_content`.

Run from the project root:

    uv run python scripts/parse_nhs.py [--force] [--db PATH]
"""

import argparse
import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from src.scraper import db, parser  # noqa: E402
from src.scraper.constants import DEFAULT_DB_PATH  # noqa: E402


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    arg_parser = argparse.ArgumentParser(
        prog="parse_nhs", description="Parse scraped NHS HTML into markdown"
    )
    arg_parser.add_argument(
        "--db",
        default=DEFAULT_DB_PATH,
        help="Path to the scraper SQLite database (default: %(default)s)",
    )
    arg_parser.add_argument(
        "--force",
        action="store_true",
        help="Re-parse every article, not just those missing from parsed_content",
    )
    return arg_parser.parse_args(argv)


def run(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)

    conn = db.connect(args.db)
    db.init_schema(conn)

    articles = db.fetch_articles_to_parse(conn, only_missing=not args.force)
    parsed = 0
    skipped: list[str] = []

    for url, html in articles:
        article = parser.parse_article(html)
        if article is None:
            skipped.append(url)
            continue
        db.upsert_parsed_content(conn, url, article.title, article.content)
        parsed += 1

    total = db.parsed_content_count(conn)
    conn.close()

    print(f"Parse complete ({len(articles)} article(s) considered)")
    print(f"  Parsed:  {parsed}")
    print(f"  Skipped: {len(skipped)}")
    for url in skipped:
        print(f"    - {url}")
    print(f"  Total in parsed_content: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

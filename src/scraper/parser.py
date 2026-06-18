"""Extract a title and markdown body from scraped NHS article HTML.

NHS pages use the `nhsuk` design system: a single `<main id="maincontent">`
content root, an `<h1>` page heading, and a `<title>` of the form
`Page name - NHS`. This parser leans on that uniform structure rather than a
statistical extractor.
"""

import re
from dataclasses import dataclass

from bs4 import BeautifulSoup
from markdownify import markdownify as html_to_markdown

TITLE_SUFFIX = " - NHS"
NOISE_TAGS = ("script", "style", "nav", "footer", "aside", "form")
_BLANK_RUN = re.compile(r"\n{3,}")


@dataclass(frozen=True)
class ParsedArticle:
    title: str
    content: str


def parse_article(html: str) -> ParsedArticle | None:
    """Parse one NHS article into a title and markdown body.

    Returns None when the page lacks a content root, has no title, or yields an
    empty body, so callers can skip and record it rather than store a blank.
    """
    soup = BeautifulSoup(html, "html.parser")

    main = soup.find("main", id="maincontent")
    if main is None:
        return None

    title = _extract_title(soup)
    if not title:
        return None

    for tag in main.find_all(NOISE_TAGS):
        tag.decompose()

    markdown = html_to_markdown(str(main), heading_style="ATX", strip=["img"])
    content = _BLANK_RUN.sub("\n\n", markdown).strip()
    if not content:
        return None

    return ParsedArticle(title=title, content=content)


def _extract_title(soup: BeautifulSoup) -> str:
    """Prefer the <h1>; fall back to <title> with the ' - NHS' suffix removed."""
    if soup.h1:
        text = soup.h1.get_text(strip=True)
        if text:
            return text
    if soup.title:
        text = soup.title.get_text(strip=True)
        if text.endswith(TITLE_SUFFIX):
            text = text[: -len(TITLE_SUFFIX)]
        return text.strip()
    return ""

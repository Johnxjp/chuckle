"""Unit tests for scraper.parser."""

from pathlib import Path

from src.scraper.parser import parse_article

FIXTURES = Path(__file__).parent / "fixtures"


def test_parse_real_article():
    html = (FIXTURES / "helping_baby_sleep_article.html").read_text(encoding="utf-8")
    article = parse_article(html)
    assert article is not None
    assert article.title == "Helping your baby to sleep"
    assert "NHS" not in article.title
    assert article.content
    assert "<" not in article.content  # markdown, not HTML


def test_noise_is_stripped():
    html = (FIXTURES / "helping_baby_sleep_article.html").read_text(encoding="utf-8")
    article = parse_article(html)
    assert article is not None
    assert "function" not in article.content.lower()  # no leaked <script> bodies


def test_title_falls_back_to_title_tag_without_h1():
    html = """
    <html><head><title>Some Page - NHS</title></head>
    <body><main id="maincontent"><p>Body text here.</p></main></body></html>
    """
    article = parse_article(html)
    assert article is not None
    assert article.title == "Some Page"
    assert "Body text here." in article.content


def test_missing_maincontent_returns_none():
    html = "<html><body><h1>Title</h1><p>No main wrapper.</p></body></html>"
    assert parse_article(html) is None


def test_empty_body_returns_none():
    html = (
        "<html><head><title>Empty - NHS</title></head>"
        "<body><main id='maincontent'>  </main></body></html>"
    )
    assert parse_article(html) is None

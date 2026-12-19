import sqlite3

import pytest

from minisearch import crawler
from minisearch.crawler import Crawler, is_article, parse_article, parse_category, title_from_href, wiki_url

ARTICLE = """<html><head><link rel="canonical" href="https://en.wikipedia.org/wiki/Hash_table"></head><body>
<h1 id="firstHeading">Hash table</h1>
<div id="mw-content-text"><div class="mw-parser-output">
<table class="infobox"><tr><td>Infobox noise</td></tr></table>
<p>A <b>hash table</b> is a <a href="/wiki/Data_structure">data structure</a> that implements an
<a href="/wiki/Associative_array#Operations">associative array</a> .<sup class="reference">[1]</sup></p>
<h2>Overview<span class="mw-editsection">[edit]</span></h2>
<ul><li>Uses a <a href="/wiki/Hash_function">hash function</a><ul><li>nested item</li></ul></li></ul>
<p>See <a href="/wiki/File:Diagram.png">a file</a> and <a href="https://example.com/x">elsewhere</a>.</p>
<h2>See also</h2><ul><li><a href="/wiki/Bloom_filter">Bloom filter</a></li></ul>
</div></div></body></html>"""

CATEGORY = """<html><body>
<div id="mw-subcategories"><a href="/wiki/Category:Hashing">Hashing</a><a href="/wiki/Special:Random">x</a></div>
<div id="mw-pages"><a href="/wiki/Hash_table">Hash table</a><a href="/wiki/Template:Foo">t</a></div>
</body></html>"""


def test_url_helpers():
    assert wiki_url("C++ (language)") == "https://en.wikipedia.org/wiki/C%2B%2B_(language)"
    assert title_from_href("/wiki/Hash_table#History") == "Hash table"
    assert title_from_href("https://de.wikipedia.org/wiki/X") is None
    assert title_from_href("/w/index.php?title=X") is None
    assert is_article("Hash table") and is_article("Ratio: a story")
    assert not is_article("Category:Algorithms") and not is_article("Talk:Hash table")


def test_parse_article():
    art = parse_article(ARTICLE, "https://en.wikipedia.org/wiki/Hash_tables")
    assert art.title == "Hash table"
    assert art.url == "https://en.wikipedia.org/wiki/Hash_table"
    assert art.text.startswith("A hash table is a data structure that implements an associative array.")
    assert "Infobox" not in art.text and "[1]" not in art.text and "[edit]" not in art.text
    assert "Overview" in art.text and "nested item" in art.text
    assert "Bloom" not in art.text
    assert art.links == ["Data structure", "Associative array", "Hash function"]


def test_section_redirects_share_the_article_url():
    html = ARTICLE.replace("wiki/Hash_table", "wiki/Hash_table#Collision_resolution", 1)
    assert parse_article(html, "https://en.wikipedia.org/wiki/Collision_resolution").url == (
        "https://en.wikipedia.org/wiki/Hash_table"
    )


def test_parse_category():
    assert parse_category(CATEGORY) == (["Category:Hashing"], ["Hash table"])


class FakeResponse:
    def __init__(self, status, text="", headers=None):
        self.status_code, self.text, self.headers = status, text, headers or {}


class FakeSession:
    def __init__(self, routes):
        self.routes, self.headers, self.calls = routes, {}, []

    def get(self, url, timeout):
        self.calls.append(url)
        res = self.routes.get(url, FakeResponse(404))
        if isinstance(res, list):
            res = res.pop(0)
        if isinstance(res, Exception):
            raise res
        return res


def long_article(title):
    body = " ".join([f"{title} is a topic in computer science with many details."] * 20)
    return f'<h1 id="firstHeading">{title}</h1><div id="mw-content-text"><div class="mw-parser-output"><p>{body}</p>'


@pytest.fixture
def no_sleep(monkeypatch):
    monkeypatch.setattr(crawler.time, "sleep", lambda s: None)


def test_crawl_end_to_end_and_resume(tmp_path, no_sleep):
    cat = wiki_url("Category:Hashing")
    sub = wiki_url("Category:Hash functions")
    routes = {
        f"{crawler.BASE}/robots.txt": FakeResponse(200, "User-agent: *\nDisallow: /wiki/Secret\nCrawl-delay: 0\n"),
        cat: FakeResponse(
            200,
            '<div id="mw-subcategories"><a href="/wiki/Category:Hash_functions">s</a></div><div id="mw-pages">'
            '<a href="/wiki/Hash_table">a</a><a href="/wiki/Secret">b</a><a href="/wiki/Stub">c</a>'
            '<a href="/wiki/Flaky">d</a><a href="/wiki/Gone">e</a></div>',
        ),
        sub: FakeResponse(200, '<div id="mw-pages"><a href="/wiki/Hash_table">a</a><a href="/wiki/SHA-1">b</a></div>'),
        wiki_url("Hash table"): FakeResponse(200, long_article("Hash table")),
        wiki_url("Stub"): FakeResponse(200, long_article("Stub")[:200]),
        wiki_url("Flaky"): [
            crawler.requests.ConnectionError(),
            FakeResponse(503, headers={"retry-after": "1"}),
            FakeResponse(200, long_article("Flaky")),
        ],
        wiki_url("SHA-1"): FakeResponse(200, long_article("SHA-1")),
    }
    db = tmp_path / "crawl.sqlite"
    c = Crawler(db, max_pages=10, max_depth=1, delay=0, session=FakeSession(routes))
    c.run(["Hashing"], log_every=1)
    con = sqlite3.connect(db)
    pages = {t for (t,) in con.execute("SELECT title FROM pages")}
    assert pages == {"Hash table", "Flaky", "SHA-1"}
    notes = dict(con.execute("SELECT url, note FROM frontier WHERE note IS NOT NULL"))
    assert notes[wiki_url("Secret")] == "robots.txt"
    assert notes[wiki_url("Gone")] == "HTTP 404"
    assert c.http.headers["User-Agent"] == crawler.USER_AGENT

    # Resuming does not re-seed or fetch anything that is already done.
    again = Crawler(db, max_pages=10, delay=0, session=FakeSession(routes))
    again.run(["Hashing"])
    assert again.http.calls == [f"{crawler.BASE}/robots.txt"]


def test_crawl_respects_caps_and_gives_up(tmp_path, no_sleep):
    cat = wiki_url("Category:Big")
    links = "".join(f'<a href="/wiki/Page_{i}">p</a>' for i in range(10))
    routes = {
        f"{crawler.BASE}/robots.txt": FakeResponse(200, "User-agent: *\nCrawl-delay: 2\n"),
        cat: FakeResponse(200, f'<div id="mw-subcategories"><a href="/wiki/Category:More">m</a></div>'
                          f'<div id="mw-pages">{links}</div>'),
        wiki_url("Page 0"): FakeResponse(500),
    }  # fmt: skip
    for i in range(1, 10):
        routes[wiki_url(f"Page {i}")] = FakeResponse(200, long_article(f"Page {i}"))
    c = Crawler(tmp_path / "c.sqlite", max_pages=2, delay=0, session=FakeSession(routes))
    c.load_robots()
    assert c.delay == 2
    c.delay = 0
    c.run(["Big"])
    con = sqlite3.connect(tmp_path / "c.sqlite")
    assert con.execute("SELECT COUNT(*) FROM frontier WHERE kind = 'article'").fetchone() == (2,)
    assert con.execute("SELECT status, tries FROM frontier WHERE url = ?", (wiki_url("Page 0"),)).fetchone() == (
        "error",
        4,
    )
    assert con.execute("SELECT note FROM frontier WHERE url = ?", (wiki_url("Category:More"),)).fetchone() == (
        "enough articles queued",
    )

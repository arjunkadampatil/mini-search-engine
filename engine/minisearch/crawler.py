"""Polite, resumable crawler for Wikipedia computer-science articles.

Walks category pages breadth-first from seed categories (up to a depth limit), queues the articles they list and
fetches them one at a time: robots.txt is obeyed, requests are at least `delay` seconds apart, the user agent names the
project, and all state lives in SQLite so an interrupted crawl continues where it stopped.

The page fetch (title, body text, links) follows the approach of my SEIR Assignment 1 fetcher.
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import time
import urllib.robotparser
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote, unquote, urldefrag, urlsplit

import requests
from bs4 import BeautifulSoup, Tag

BASE = "https://en.wikipedia.org"
USER_AGENT = "MiniSearchEngine/1.0 (student project; +https://github.com/arjunkadampatil/mini-search-engine)"
SEED_CATEGORIES = [
    "Algorithms",
    "Data structures",
    "Programming languages",
    "Operating systems",
    "Computer networking",
    "Databases",
    "Machine learning",
    "Artificial intelligence",
    "Cryptography",
    "Computer architecture",
    "Software engineering",
    "Theory of computation",
    "Computer graphics",
    "Distributed computing",
    "Information retrieval",
    "Compilers",
    "Computer security",
    "Natural language processing",
    "Computer vision",
]
STOP_SECTIONS = {
    "see also",
    "references",
    "notes",
    "further reading",
    "external links",
    "bibliography",
    "sources",
    "citations",
    "footnotes",
    "notes and references",
    "works cited",
}
DROP = (
    "style, script, sup.reference, .mw-editsection, .navbox, .vertical-navbox, .reflist, .references, .hatnote, "
    ".shortdescription, .ambox, .metadata, .sidebar, .infobox, .noprint, .mw-references-wrap, .toc, #toc, table, "
    "figure, .thumb, .mwe-math-element, .mw-empty-elt, .reference, .navigation-not-searchable"
)


def wiki_url(title: str) -> str:
    return f"{BASE}/wiki/{quote(title.replace(' ', '_'), safe="/:(),'!*-._~")}"


def title_from_href(href: str) -> str | None:
    """'/wiki/Hash_table#History' -> 'Hash table'; None for other namespaces or other sites."""
    parts = urlsplit(href)
    if parts.netloc not in ("", "en.wikipedia.org") or not parts.path.startswith("/wiki/"):
        return None
    title = unquote(parts.path[len("/wiki/") :]).replace("_", " ").strip()
    return title or None


def is_article(title: str) -> bool:
    return ":" not in title or title.split(":", 1)[0] not in {
        "Category",
        "File",
        "Help",
        "Portal",
        "Special",
        "Talk",
        "Template",
        "Wikipedia",
        "Draft",
        "Module",
        "Template talk",
        "User",
        "MediaWiki",
        "Book",
        "TimedText",
    }


@dataclass
class Article:
    title: str
    url: str
    text: str
    links: list[str]


def parse_article(html: str, url: str) -> Article:
    soup = BeautifulSoup(html, "lxml")
    canonical = soup.find("link", rel="canonical")
    # A redirect into a section (Binary_CORDIC -> CORDIC#Binary) is the same page as the article itself.
    url = urldefrag(canonical["href"] if isinstance(canonical, Tag) and canonical.get("href") else url).url
    heading = soup.find(id="firstHeading")
    title = heading.get_text(" ", strip=True) if heading else (title_from_href(urlsplit(url).path) or url)
    body = soup.select_one("#mw-content-text .mw-parser-output") or soup.body or soup
    for el in body.select(DROP):
        el.decompose()
    lines: list[str] = []
    links: list[str] = []
    for el in body.find_all(["h2", "h3", "h4", "p", "li", "dd", "blockquote"]):
        # Skip list items nested in another captured element (they are part of its text already).
        if el.name in ("li", "dd") and el.find_parent(["li", "dd", "blockquote"]):
            continue
        if el.name in ("h2", "h3", "h4"):
            name = el.get_text(" ", strip=True)
            if el.name == "h2" and name.lower() in STOP_SECTIONS:
                break
            lines.append(f"\n{name}")
            continue
        text = re.sub(r"\s+([,.;:!?)\]])", r"\1", " ".join(el.get_text(" ", strip=True).split())).replace("( ", "(")
        if text:
            lines.append(text)
        for a in el.find_all("a", href=True):
            t = title_from_href(a["href"])
            if t and is_article(t):
                links.append(t)
    text = "\n".join(lines).strip()
    return Article(title=title, url=url, text=text, links=list(dict.fromkeys(links)))


def parse_category(html: str) -> tuple[list[str], list[str]]:
    """Returns (subcategory titles, article titles) listed on a category page."""
    soup = BeautifulSoup(html, "lxml")
    subcats = [title_from_href(a["href"]) for a in soup.select("#mw-subcategories a[href]")]
    pages = [title_from_href(a["href"]) for a in soup.select("#mw-pages a[href]")]
    return (
        [t for t in subcats if t and t.startswith("Category:")],
        [t for t in pages if t and is_article(t)],
    )


SCHEMA = """
CREATE TABLE IF NOT EXISTS frontier (
  url TEXT PRIMARY KEY, kind TEXT NOT NULL, depth INTEGER NOT NULL, seq INTEGER NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending', tries INTEGER NOT NULL DEFAULT 0, note TEXT
);
CREATE INDEX IF NOT EXISTS frontier_next ON frontier (status, depth, seq);
CREATE TABLE IF NOT EXISTS pages (
  url TEXT PRIMARY KEY, requested TEXT NOT NULL, title TEXT NOT NULL, text TEXT NOT NULL,
  links TEXT NOT NULL, fetched_at REAL NOT NULL
);
"""


class Crawler:
    def __init__(self, db: Path, max_pages: int = 5000, max_depth: int = 2, delay: float = 1.0, session=None):
        self.db = sqlite3.connect(db)
        self.db.executescript(SCHEMA)
        self.max_pages, self.max_depth, self.delay = max_pages, max_depth, delay
        self.article_cap = int(max_pages * 1.2)  # some articles turn out to be redirects, stubs or failures
        self.http = session or requests.Session()
        self.http.headers.update({"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"})
        self.robots = urllib.robotparser.RobotFileParser()
        self.last_request = 0.0

    def load_robots(self) -> None:
        res = self.http.get(f"{BASE}/robots.txt", timeout=30)
        self.last_request = time.monotonic()
        self.robots.parse(res.text.splitlines())
        delay = self.robots.crawl_delay(USER_AGENT)
        if delay:
            self.delay = max(self.delay, float(delay))

    def seed(self, categories: list[str]) -> None:
        for c in categories:
            self.enqueue(wiki_url(f"Category:{c}"), "category", 0)
        self.db.commit()

    def enqueue(self, url: str, kind: str, depth: int) -> None:
        seq = self.db.execute("SELECT COALESCE(MAX(seq), 0) + 1 FROM frontier").fetchone()[0]
        self.db.execute(
            "INSERT OR IGNORE INTO frontier (url, kind, depth, seq) VALUES (?, ?, ?, ?)", (url, kind, depth, seq)
        )

    def counts(self) -> tuple[int, int]:
        pages = self.db.execute("SELECT COUNT(*) FROM pages").fetchone()[0]
        queued = self.db.execute("SELECT COUNT(*) FROM frontier WHERE kind = 'article'").fetchone()[0]
        return pages, queued

    def fetch(self, url: str) -> requests.Response | None:
        wait = self.delay - (time.monotonic() - self.last_request)
        if wait > 0:
            time.sleep(wait)
        self.last_request = time.monotonic()
        try:
            return self.http.get(url, timeout=30)
        except requests.RequestException:
            return None

    def next_item(self):
        return self.db.execute(
            "SELECT url, kind, depth, tries FROM frontier WHERE status = 'pending' ORDER BY depth, seq LIMIT 1"
        ).fetchone()

    def step(self) -> bool:
        """Processes one frontier entry. Returns False when the crawl is finished."""
        pages, queued = self.counts()
        item = self.next_item()
        if item is None or pages >= self.max_pages:
            return False
        url, kind, depth, tries = item
        if kind == "category" and queued >= self.article_cap:
            self.mark(url, "skipped", "enough articles queued")
            return True
        if not self.robots.can_fetch(USER_AGENT, url):
            self.mark(url, "skipped", "robots.txt")
            return True
        if (
            kind == "article"
            and self.db.execute("SELECT 1 FROM pages WHERE url = ? OR requested = ?", (url, url)).fetchone()
        ):
            self.mark(url, "skipped", "already fetched")
            return True
        res = self.fetch(url)
        if res is None or res.status_code in (429, 500, 502, 503, 504):
            retry_after = res.headers.get("retry-after", "") if res is not None else ""
            time.sleep(float(retry_after) if retry_after.isdigit() else min(60, 5 * 2**tries))
            status = "pending" if tries < 3 else "error"
            self.db.execute("UPDATE frontier SET tries = tries + 1, status = ? WHERE url = ?", (status, url))
            self.db.commit()
            return True
        if res.status_code != 200:
            self.mark(url, "error", f"HTTP {res.status_code}")
            return True
        if kind == "category":
            subcats, articles = parse_category(res.text)
            if depth < self.max_depth:
                for c in subcats:
                    self.enqueue(wiki_url(c), "category", depth + 1)
            room = max(0, self.article_cap - queued)
            for t in articles[:room]:
                self.enqueue(wiki_url(t), "article", depth + 1)
        else:
            art = parse_article(res.text, url)
            if len(art.text) >= 500 and not self.db.execute("SELECT 1 FROM pages WHERE url = ?", (art.url,)).fetchone():
                self.db.execute(
                    "INSERT INTO pages (url, requested, title, text, links, fetched_at) VALUES (?, ?, ?, ?, ?, ?)",
                    (art.url, url, art.title, art.text, json.dumps(art.links), time.time()),
                )
        self.mark(url, "done")
        return True

    def mark(self, url: str, status: str, note: str | None = None) -> None:
        self.db.execute("UPDATE frontier SET status = ?, note = ? WHERE url = ?", (status, note, url))
        self.db.commit()

    def run(self, seeds: list[str], log_every: int = 50) -> None:
        self.load_robots()
        if not self.db.execute("SELECT 1 FROM frontier LIMIT 1").fetchone():
            self.seed(seeds)
        n = 0
        while self.step():
            n += 1
            if n % log_every == 0:
                pages, queued = self.counts()
                print(f"{n} requests, {pages} pages saved, {queued} articles queued", flush=True)
        print("crawl finished:", self.counts()[0], "pages", flush=True)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description="Crawl Wikipedia computer-science articles politely.")
    p.add_argument("--db", type=Path, default=Path("data/crawl.sqlite"))
    p.add_argument("--max-pages", type=int, default=5000)
    p.add_argument("--max-depth", type=int, default=2, help="category depth below the seed categories")
    p.add_argument("--delay", type=float, default=1.0, help="minimum seconds between requests")
    a = p.parse_args(argv)
    a.db.parent.mkdir(parents=True, exist_ok=True)
    Crawler(a.db, a.max_pages, a.max_depth, a.delay).run(SEED_CATEGORIES)


if __name__ == "__main__":
    main()

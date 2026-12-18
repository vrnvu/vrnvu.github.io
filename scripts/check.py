"""Build both variants from scratch. Only production may become a Pages artifact."""
import csv
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urljoin, urlsplit


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def writing(status):
    output = subprocess.check_output(["hugo", "list", status], text=True)
    return {row["permalink"] for row in csv.DictReader(output.splitlines())
            if row["kind"] == "page" and row["section"] == "writing"}


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.meta = {}
        self.ids = set()
        self.links = []
        self.markdown = None
        self.description = self.canonical = None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "meta":
            self.meta[a.get("property") or a.get("name")] = a.get("content")
        if tag == "meta" and a.get("name") == "description":
            self.description = a.get("content")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "link" and a.get("rel") == "alternate" and a.get("type") == "text/markdown":
            self.markdown = a.get("href")
        if tag in ("a", "link", "img"):
            self.links.append(a.get("href") or a.get("src") or "")


def check(root, expected):
    base = ET.parse(root / "index.xml").findtext("channel/link")
    pages = {}
    articles = set()
    author = None
    alternates = set()
    guide = (root / "llms.txt").read_text()
    require(guide.startswith("# Arnau Díaz\n\n> ") and "## When to use this site" in guide,
            "Missing llms.txt identity or guidance")
    recovery = (root / "404.md").read_text()
    for path in ["writing/index.md", "llms.txt", "sitemap.xml"]:
        require(f"({base}{path})" in recovery, f"Missing recovery link to {path}")
    for path in re.findall(r"\]\(" + re.escape(base) + r"([^)]+)\)", guide + recovery):
        require((root / path).is_file(), f"Broken agent link: {path}")
    require("[About Arnau Díaz](" + base + "index.md)" in guide, "Missing author guide")
    for file in root.rglob("*.html"):
        html = file.read_text()
        if 'http-equiv=refresh' in html:  # Hugo aliases
            continue
        url = urljoin(base, str(file.relative_to(root)).removesuffix("index.html"))
        page = pages[url] = Page(html)
        require(page.description and page.canonical == url, f"Bad metadata on {url}")
        alternate = file.with_suffix(".md")
        require(page.markdown == urljoin(base, str(alternate.relative_to(root))),
                f"Incorrect Markdown alternate on {url}")
        alternates.add(alternate)
        md = alternate.read_text()
        require(md.startswith("# ") and "{{<" not in md, f"Invalid Markdown on {url}")
        if file.name == "index.html":
            require(f"[Canonical page]({url})" in md, f"Missing Markdown canonical on {url}")
        if url in expected:
            require("Arnau Díaz · " in md and len(md.split(f"]({url})", 1)[1].strip()) > 0,
                    f"Missing author or essay text on {url}")
        if url == base or url == urljoin(base, "writing/"):
            require(all(f"]({essay})" in md for essay in expected), f"Incomplete archive on {url}")
        if file.name == "404.html":
            require(base + "sitemap.xml" in page.links and base + "llms.txt" in page.links,
                    "404 lacks recovery links")
        image = page.meta.get("og:image", "")
        require(image.startswith(base) and image == page.meta.get("twitter:image"),
                f"Invalid social image on {url}")
        page.links.append(image)
        if url in expected:
            output = root / urlsplit(image).path.lstrip("/")
            require(output.parent == root / "og" and output.name.startswith(file.parent.name + "."),
                    f"Wrong card on {url}")
            with output.open("rb") as png:
                header = png.read(24)
            require(header.startswith(b"\x89PNG") and header[16:] == bytes.fromhex("000004b000000276"),
                    f"Expected a 1200x630 PNG on {url}")
        else:
            require("/og/" not in image, f"Unexpected essay card on {url}")
        for raw in re.findall(r'<script type="?application/ld\+json"?>(.*?)</script>', html, re.S):
            data = json.loads(raw)
            if url == base and "@graph" in data:
                graph = {node["@type"]: node for node in data["@graph"]}
                author = graph["Person"]
                require(author["name"] == "Arnau Díaz" and author["url"] == base
                        and author["description"] and author["sameAs"]
                        and graph["ProfilePage"]["url"] == base
                        and graph["ProfilePage"]["mainEntity"]["@id"] == author["@id"]
                        and graph["WebSite"]["alternateName"] == urlsplit(base).hostname,
                        "Inconsistent homepage identity")
            if data.get("@type") == "BlogPosting":
                require(data["author"]["@id"] == base + "#person", f"Bad author on {url}")
                articles.add(url)
                require(data.get("description") == page.description, f"Description mismatch on {url}")
    require(author and author["@id"] == base + "#person", "Missing homepage Person")
    require(alternates == set(root.rglob("*.md")),
            "Markdown contains unexpected pages")
    require(articles == expected, f"Unexpected or missing essays: {articles ^ expected}")
    for url, page in pages.items():
        for link in page.links:
            target = urlsplit(urljoin(url, link))
            if target.netloc != urlsplit(base).netloc:
                continue
            path = root / unquote(target.path).lstrip("/")
            if path.is_dir():
                path /= "index.html"
            require(path.is_file(), f"Broken link on {url}: {link}")
            dest = target._replace(query="", fragment="").geturl()
            if target.fragment and dest in pages:
                require(unquote(target.fragment) in pages[dest].ids, f"Missing anchor on {url}: {link}")
    sitemap = {e.text for e in ET.parse(root / "sitemap.xml").findall(".//{*}loc")}
    require(sitemap == set(pages) - {urljoin(base, "404.html")}, "Sitemap differs from site")
    entries = ET.parse(root / "index.xml").findall("channel/item")
    require(len(entries) == len(expected) and {e.findtext("link") for e in entries} == expected,
            "RSS must contain each essay exactly once")
    for item in entries:
        require(parsedate_to_datetime(item.findtext("pubDate")).year > 1, "Missing RSS date")
    print(f"Checked {len(pages)} pages and {len(entries)} RSS entries")


with TemporaryDirectory() as temp:
    published, drafts = writing("published"), writing("drafts")
    require(published and published.isdisjoint(drafts), "Invalid publishing state")
    for preview in (False, True):
        root = Path(temp) / ("preview" if preview else "production")
        if not preview and "--pages" in sys.argv:
            root = Path("public")
            require(not root.exists(), "Pages requires a clean checkout")
        subprocess.run(["npm", "run", "build", "--", "--destination", str(root),
                        *(["--buildDrafts"] if preview else [])], check=True)
        if not preview:
            for draft in drafts:
                path = root / urlsplit(draft).path.strip("/") / "index.html"
                require(not path.exists(), f"Draft rendered in production: {draft}")
        check(root, published | drafts if preview else published)

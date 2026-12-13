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
        if tag in ("a", "link", "img"):
            self.links.append(a.get("href") or a.get("src") or "")


def check(root, expected):
    base = ET.parse(root / "index.xml").findtext("channel/link")
    pages = {}
    articles = set()
    for file in root.rglob("*.html"):
        html = file.read_text()
        if 'http-equiv=refresh' in html:  # Hugo aliases
            continue
        url = urljoin(base, str(file.relative_to(root)).removesuffix("index.html"))
        page = pages[url] = Page(html)
        require(page.description and page.canonical == url, f"Bad metadata on {url}")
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
            if data.get("@type") == "BlogPosting":
                articles.add(url)
                require(data.get("description") == page.description, f"Description mismatch on {url}")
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

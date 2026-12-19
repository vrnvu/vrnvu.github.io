"""Build both variants from scratch. Only production may become a Pages artifact."""
import csv
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urljoin, urlsplit


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def writing(status, converted):
    output = subprocess.check_output(["hugo", "list", status], text=True)
    return {row["permalink"]: json.JSONDecoder().raw_decode((converted / row["path"]).read_text())[0]
            for row in csv.DictReader(output.splitlines())
            if row["kind"] == "page" and row["section"] == "writing"}


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.meta = {}
        self.ids = set()
        self.links = []
        self.essay_links = []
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
        if tag == "a" and a.get("class") in ("fe", "entry"):
            self.essay_links.append(a["href"])
        if tag in ("a", "link", "img"):
            self.links.append(a.get("href") or a.get("src") or "")


def check_discovery(base, pages, guide, author, featured, archive, posts, front_matter):
    profiles = {"https://github.com/vrnvu", "https://github.com/arnauio",
                "https://www.linkedin.com/in/arnaudiaz/"}
    require(set(author["sameAs"]) == profiles and all(f"({p})" in guide for p in profiles),
            "Profile links disagree")
    require("## Open source contributions" in guide and "## Selected writing" in guide,
            "Missing contributions or selected writing")
    selected = guide.split("## Selected writing", 1)[1].split("## ", 1)[0]
    visible = [urljoin(base, link) for link in pages[base].essay_links]
    require(visible and visible == re.findall(r"\]\(([^)]+)\)", selected)
            and visible == [post["url"] for post in featured],
            "Featured essays differ between homepage, guide and ProfilePage")
    require(archive and archive["@type"] == "ItemList" and archive["numberOfItems"] == len(posts),
            "Missing or incomplete writing ItemList")
    items = archive["itemListElement"]
    order = [urljoin(base, link) for link in pages[base + "writing/"].essay_links]
    require([entry["position"] for entry in items] == list(range(1, len(posts) + 1))
            and [entry["item"]["url"] for entry in items] == order and set(order) == set(posts),
            "Archive structured data differs from visible writing")
    for ref in featured + [entry["item"] for entry in items]:
        post = posts[ref["url"]]
        require(ref["@type"] == "BlogPosting" and ref["headline"] == post["headline"]
                and ref["@id"] == post["@id"] == post["url"] + "#article"
                and post["isPartOf"]["@id"] == base + "#website"
                and post["publisher"]["@id"] == author["@id"],
                f"Inconsistent article reference: {ref}")
    require(all(ref["author"]["@id"] == author["@id"] for ref in featured),
            "Featured author mismatch")
    entries = re.findall(r"^- \[[^\n]+\]\([^\n]+/index\.md\): .*?(?:\n\n  .+)*$", guide, re.M)
    expected = set()
    for url, post in posts.items():
        front = front_matter[url]
        summary = front.get("discovery") or post["description"]
        if front.get("discovery"):
            require(post["description"] == front["description"] and summary not in pages[url].description,
                    f"Discovery summary leaked into metadata on {url}")
        paragraphs = [line for line in summary.strip().splitlines() if line]
        text = "\n\n  ".join(paragraphs)
        expected.add(f'- [{post["headline"]}]({url}index.md): {text} [HTML]({url})')
    require(len(entries) == len(posts) and set(entries) == expected,
            f"Missing, duplicate or stale guide entries: {expected ^ set(entries)}")


def check(root, front_matter):
    expected = set(front_matter)
    base = ET.parse(root / "index.xml").findtext("channel/link")
    pages = {}
    articles = set()
    author = featured = archive = None
    posts = {}
    alternates = set()
    guide = (root / "llms.txt").read_text()
    require(guide.startswith("# Arnau Díaz\n\n> ") and "## When to use this site" in guide,
            "Missing llms.txt identity or guidance")
    recovery = (root / "404.md").read_text()
    for path in ["writing/index.md", "llms.txt", "sitemap.xml"]:
        require(f"({base}{path})" in recovery, f"Missing recovery link to {path}")
    for path in re.findall(r"\]\(" + re.escape(base) + r"([^)]+)\)", guide + recovery):
        require((root / path / "index.html" if path.endswith("/") else root / path).is_file(), f"Broken agent link: {path}")
    require("[About me](" + base + "index.md)" in guide, "Missing author guide")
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
                featured = graph["ProfilePage"]["hasPart"]
                require(author["name"] == "Arnau Díaz" and author["url"] == base
                        and author["description"] and author["sameAs"]
                        and graph["ProfilePage"]["url"] == base
                        and graph["ProfilePage"]["mainEntity"]["@id"] == author["@id"]
                        and graph["WebSite"]["alternateName"] == urlsplit(base).hostname,
                        "Inconsistent homepage identity")
            if url == base + "writing/" and data.get("@type") == "CollectionPage":
                archive = data["mainEntity"]
            if data.get("@type") == "BlogPosting":
                title = data["headline"]
                require(md.splitlines()[0] == "# " + title and f"<h1>{title}</h1>" in unescape(html),
                        f"Editorial title mismatch on {url}")
                for prefix in ("og", "twitter"):
                    require(page.meta.get(prefix + ":title") == title and
                            page.meta.get(prefix + ":description") == page.description,
                            f"Social metadata mismatch on {url}")
                require(f"<title>{title} · Arnau Díaz</title>" in unescape(html),
                        f"HTML title mismatch on {url}")
                posts[url] = data
                require(data["author"]["@id"] == base + "#person", f"Bad author on {url}")
                articles.add(url)
                require(data.get("description") == page.description, f"Description mismatch on {url}")
    require(author and author["@id"] == base + "#person", "Missing homepage Person")
    check_discovery(base, pages, guide, author, featured, archive, posts, front_matter)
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
    converted = Path(temp) / "converted"
    subprocess.run(["hugo", "convert", "toJSON", "--output", str(converted), "--quiet"], check=True)
    published, drafts = writing("published", converted), writing("drafts", converted)
    require(published and published.keys().isdisjoint(drafts), "Invalid publishing state")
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

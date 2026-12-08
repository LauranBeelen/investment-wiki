#!/usr/bin/env python3
"""Capture web articles as text into raw/articles/.

Usage:
    python3 tools/article_capture.py URL=slug [URL=slug ...]

For each pair, downloads the page, takes the text of its article body and
writes raw/articles/<slug>-raw.md. Paragraphs are numbered in square brackets
so that a wiki page can cite one, e.g. "para. 12". Images are not downloaded;
each is marked where it stood with its address and alternative text.

The host must be on the cloud environment's allowed list. An existing capture
is never overwritten: raw files are not edited after capture.

The page is downloaded with curl when it is installed, with a browser's
headers, because some sites refuse a plain script or answer only over HTTP/2.
Without curl, Python's own client is used. No Python packages are needed.
"""

import datetime
import html.parser
import pathlib
import re
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "raw" / "articles"

# Class names that mark the article body in common blog software, best first.
BODY_CLASSES = ["gh-content", "post-content", "entry-content", "article-body", "post-body"]
BODY_TAGS = ["article", "main"]
SKIP = {"script", "style", "noscript", "svg", "form", "nav", "aside", "footer", "button", "iframe"}
BLOCKS = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "blockquote", "pre", "tr", "figcaption", "dt", "dd"}
VOID = {"img", "br", "hr", "meta", "link", "input", "source", "wbr", "area", "base", "col", "embed", "track"}

# Some sites answer a plain script with "403 Forbidden" or an error page and
# serve the article only to a request that carries a browser's headers.
BROWSER_HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
}


class Page(html.parser.HTMLParser):
    """Collects page metadata and the text blocks of the article body."""

    def __init__(self, base_url, wanted):
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.wanted = wanted          # ("class", name) or ("tag", name) or None for the whole body
        self.meta = {}
        self.title_text = []
        self.in_title = False
        self.depth = 0                # depth inside the wanted element; 0 means outside
        self.skip_depth = 0
        self.blocks = []              # (kind, text)
        self.current = None           # [kind, [text parts]]
        self.found = False

    # -- helpers
    def _open(self, kind):
        self._close()
        self.current = [kind, []]

    def _close(self):
        if self.current:
            text = re.sub(r"\s+", " ", "".join(self.current[1])).strip()
            if text:
                self.blocks.append((self.current[0], text))
        self.current = None

    def _text(self, data):
        if self.current is None:
            self.current = ["p", []]
        self.current[1].append(data)

    # -- parser events
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            key = a.get("property") or a.get("name")
            if key and a.get("content") and key not in self.meta:
                self.meta[key] = a["content"]
        if tag == "title":
            self.in_title = True
        if self.depth == 0:
            classes = (a.get("class") or "").split()
            hit = (
                self.wanted is None and tag == "body"
                or self.wanted and self.wanted[0] == "class" and self.wanted[1] in classes
                or self.wanted and self.wanted[0] == "tag" and self.wanted[1] == tag
            )
            if hit and not self.found:
                self.found = True
                self.depth = 1
            return
        if tag not in VOID:
            self.depth += 1
        if self.skip_depth:
            if tag not in VOID:
                self.skip_depth += 1
            return
        if tag in SKIP:
            self.skip_depth = 1
            return
        if tag in BLOCKS:
            self._open(tag)
        elif tag == "br":
            self._text(" ")
        elif tag in ("td", "th"):
            self._text(" | ")
        elif tag == "img":
            src = a.get("src") or a.get("data-src") or ""
            alt = (a.get("alt") or "").strip()
            self._close()
            if src.startswith("data:"):
                # An image embedded in the page as text. Never copy it into the capture.
                where = f"embedded in the page itself as {src[5:src.find(';')] or 'data'}, about {len(src) // 1000} thousand characters, left out"
            else:
                where = urllib.parse.urljoin(self.base_url, src)
            self.blocks.append(("img", f"Image: {where}" + (f" (alternative text: {alt})" if alt else "")))
        elif tag == "a" and a.get("href"):
            self._text("[")
            self.current.append(urllib.parse.urljoin(self.base_url, a["href"]))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if self.depth == 0 or tag in VOID:
            return
        self.depth -= 1
        if self.skip_depth:
            self.skip_depth -= 1
            return
        if self.depth == 0:
            self._close()
            return
        if tag in BLOCKS:
            self._close()
        elif tag == "a" and self.current and len(self.current) > 2:
            self.current[1].append(f"]({self.current.pop()})")

    def handle_data(self, data):
        if self.in_title:
            self.title_text.append(data)
        if self.depth and not self.skip_depth:
            if data.strip() or self.current:
                self._text(data)


def fetch(url):
    """Download a page. curl is tried first because it speaks HTTP/2, which some sites require."""
    curl = shutil.which("curl")
    if curl:
        command = [curl, "-sS", "-L", "--fail", "--compressed", "--max-time", "60", "-w", "\n%{content_type}"]
        for name, value in BROWSER_HEADERS.items():
            command += ["-H", f"{name}: {value}"]
        done = subprocess.run(command + [url], capture_output=True)
        if done.returncode == 0:
            body, _, content_type = done.stdout.rpartition(b"\n")
            found = re.search(r"charset=([\w-]+)", content_type.decode("ascii", "replace"))
            return body.decode(found.group(1) if found else "utf-8", errors="replace")
    request = urllib.request.Request(url, headers=BROWSER_HEADERS)
    with urllib.request.urlopen(request, timeout=60) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def parse(url, text):
    """Try each way of finding the article body; keep the first that yields text."""
    choices = [("class", c) for c in BODY_CLASSES] + [("tag", t) for t in BODY_TAGS] + [None]
    for wanted in choices:
        page = Page(url, wanted)
        page.feed(text)
        page.close()
        if sum(len(t.split()) for k, t in page.blocks if k != "img") >= 100:
            return page, wanted
    return page, None


def render(blocks):
    lines, number = [], 0
    for kind, text in blocks:
        if kind == "img":
            lines.append(f"({text})")
        elif kind.startswith("h") and len(kind) == 2:
            lines.append("#" * min(int(kind[1]) + 1, 6) + " " + text)
        else:
            number += 1
            mark = {"li": "- ", "blockquote": "> "}.get(kind, "")
            lines.append(f"[{number}] {mark}{text.strip(' |') if kind == 'tr' else text}")
    return "\n\n".join(lines), number


def capture(url, slug):
    target = OUT / f"{slug}-raw.md"
    if target.exists():
        return f"{slug}: already captured, left as it is"
    page, wanted = parse(url, fetch(url))
    body, paragraphs = render(page.blocks)
    words = sum(len(t.split()) for k, t in page.blocks if k != "img")
    if words < 100:
        return f"{slug}: only {words} words found, nothing written. The page may need a login or build its text with scripts."
    images = sum(1 for k, _ in page.blocks if k == "img")
    meta = page.meta
    title = meta.get("og:title") or re.sub(r"\s+", " ", "".join(page.title_text)).strip() or slug
    host = urllib.parse.urlparse(url).netloc
    published = (meta.get("article:published_time") or meta.get("date") or "")[:10] or "not stated on the page"
    modified = (meta.get("article:modified_time") or "")[:10]
    where = "the whole page body" if wanted is None else f"the page's `{wanted[1]}` element"
    header = [
        f"# Raw capture: {title}",
        "",
        f"- Site: {meta.get('og:site_name') or host} ({host})",
        f"- Author: {meta.get('author') or meta.get('twitter:data1') or 'not stated in the page data'}",
        f"- URL: {url}",
        f"- Published: {published}" + (f" (page last modified {modified})" if modified and modified != published else ""),
        f"- Retrieved: {datetime.date.today().isoformat()}",
        f"- Method: page downloaded by `tools/article_capture.py`; text taken from {where} ({words} words, {paragraphs} numbered paragraphs).",
        "- Reading aid: the number in square brackets at the start of each paragraph was added at capture, for citing. Headings are not numbered.",
        f"- Not captured: {images} image(s). Each is marked where it stood with its address. Charts and tables published as images have to be opened from that address."
        if images else "- Not captured: nothing; the article has no images.",
        "",
        "Everything below this line is the extracted text, unedited apart from the paragraph numbers.",
        "",
        "---",
        "",
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(header) + "\n" + body + "\n", encoding="utf-8")
    return f"{slug}: {words} words, {paragraphs} paragraphs, {images} image(s) -> {target.relative_to(ROOT)}"


def main(args):
    if not args or any("=" not in a for a in args):
        print(__doc__)
        return 2
    failed = 0
    for i, arg in enumerate(args):
        url, slug = arg.rsplit("=", 1)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            print(f"{slug}: not a kebab-case slug, skipped")
            failed += 1
            continue
        if i:
            time.sleep(1)
        try:
            print(capture(url, slug))
        except Exception as error:  # report and carry on with the rest
            print(f"{slug}: failed ({error})")
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

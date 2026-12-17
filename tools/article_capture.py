#!/usr/bin/env python3
"""Capture web articles as text into raw/articles/.

Usage:
    python3 tools/article_capture.py URL=slug [URL=slug ...]

    python3 tools/article_capture.py --into slug [--title "Title"] URL [URL ...]

For each pair, downloads the page, takes the text of its article body and
writes raw/articles/<slug>-raw.md. Paragraphs are numbered in square brackets
so that a wiki page can cite one, e.g. "para. 12". Images are not downloaded;
each is marked where it stood with its address and alternative text.

With --into, several pages of one site are written to a single file as parts
1, 2, 3 and so on, and the paragraph numbers run on from one part to the next,
so that one source page can cite all of them. Nothing is written unless every
page was read.

A URL that ends in #name captures only the element whose id is that name. It
is meant for a long reference page of which a few sections are wanted.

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
        self.wanted = wanted          # ("class", name), ("tag", name), ("id", name) or None for the whole body
        self.meta = {}
        self.title_text = []
        self.in_title = False
        self.depth = 0                # 1 while inside the wanted element; 0 means outside
        self.end_tag = None           # the wanted element's own tag: its matching end tag ends the capture
        self.nested = 0               # elements of that same tag open inside it
        self.skip_tag = None          # tag of the element being left out, or None
        self.skip_nested = 0
        self.blocks = []              # (kind, text)
        self.current = None           # [kind, [text parts]]
        self.found = False

    # -- helpers
    def _open(self, kind):
        self._close()
        self.current = [kind, []]

    def _close(self):
        if self.current:
            raw = "".join(self.current[1])
            if self.current[0] == "pre":
                # Preformatted text has no paragraph tags. A blank line is the only
                # paragraph break it has, so each run of lines becomes one paragraph.
                parts = re.split(r"\r?\n[ \t]*\r?\n", raw)
            else:
                parts = [raw]
            for part in parts:
                text = re.sub(r"\s+", " ", part).strip()
                if text:
                    self.blocks.append((self.current[0] if len(parts) == 1 else "p", text))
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
                or self.wanted and self.wanted[0] == "id" and self.wanted[1] == a.get("id")
            )
            if hit and not self.found and tag not in VOID:
                self.found = True
                self.depth = 1
                self.end_tag = tag
            return
        # Pages are not always well formed, so nothing here counts every tag.
        # The capture ends at the end tag that matches the wanted element, and
        # a left-out element ends at the end tag that matches it.
        if tag == self.end_tag:
            self.nested += 1
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_nested += 1
            return
        if tag in SKIP:
            self.skip_tag = tag
            self.skip_nested = 0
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
        if tag == self.end_tag:
            if self.nested == 0:
                self._close()
                self.depth = 0
                self.skip_tag = None
                return
            self.nested -= 1
        if self.skip_tag:
            if tag == self.skip_tag:
                if self.skip_nested == 0:
                    self.skip_tag = None
                else:
                    self.skip_nested -= 1
            return
        if tag in BLOCKS:
            self._close()
        elif tag == "a" and self.current and len(self.current) > 2:
            self.current[1].append(f"]({self.current.pop()})")

    def handle_data(self, data):
        if self.in_title:
            self.title_text.append(data)
        if self.depth and not self.skip_tag:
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
    """Try each way of finding the article body; keep the first that yields text.

    A URL with a #name fragment asks for the element with that id and nothing else.
    """
    fragment = urllib.parse.urlparse(url).fragment
    if fragment:
        page = Page(url, ("id", fragment))
        page.feed(text)
        page.close()
        return page, ("id", fragment)
    choices = [("class", c) for c in BODY_CLASSES] + [("tag", t) for t in BODY_TAGS] + [None]
    for wanted in choices:
        page = Page(url, wanted)
        page.feed(text)
        page.close()
        if sum(len(t.split()) for k, t in page.blocks if k != "img") >= 100:
            return page, wanted
    return page, None


def render(blocks, number=0, top=2):
    """Blocks as text. Numbering starts after `number`; headings start at level `top`."""
    lines = []
    for kind, text in blocks:
        if kind == "img":
            lines.append(f"({text})")
        elif kind.startswith("h") and len(kind) == 2:
            lines.append("#" * min(int(kind[1]) + top - 1, 6) + " " + text)
        else:
            if kind == "tr":
                text = text.strip(" |")
                if not text:      # a table row with nothing in its cells
                    continue
            number += 1
            mark = {"li": "- ", "blockquote": "> "}.get(kind, "")
            lines.append(f"[{number}] {mark}{text}")
    return "\n\n".join(lines), number


def taken_from(wanted):
    if wanted is None:
        return "the whole page body"
    if wanted[0] == "id":
        return f"the element with id `{wanted[1]}`"
    return f"the page's `{wanted[1]}` element"


def capture_into(slug, urls, title=None):
    """Write several pages to one file as parts 1, 2, 3 ..., with paragraph numbers that run on."""
    target = OUT / f"{slug}-raw.md"
    if target.exists():
        return f"{slug}: already captured, left as it is", 0
    parts, number, total_words, total_images = [], 0, 0, 0
    fetched = {}                      # one download per page, however many of its sections are wanted
    for i, url in enumerate(urls):
        address = urllib.parse.urldefrag(url)[0]
        if address not in fetched:
            if fetched:
                time.sleep(1)
            fetched[address] = fetch(address)
        page, wanted = parse(url, fetched[address])
        words = sum(len(t.split()) for k, t in page.blocks if k != "img")
        if words < 30:
            return f"{slug}: only {words} words found at {url}, nothing written.", 1
        first = number + 1
        body, number = render(page.blocks, number)
        images = sum(1 for k, _ in page.blocks if k == "img")
        name = page.meta.get("og:title") or re.sub(r"\s+", " ", "".join(page.title_text)).strip() or url
        if wanted and wanted[0] == "id":
            name = f"{name}: section `{wanted[1]}`"
        parts.append((i + 1, name, url, taken_from(wanted), words, first, number, images, body))
        total_words += words
        total_images += images
    hosts = sorted({urllib.parse.urlparse(u).netloc for u in urls})
    header = [
        f"# Raw capture: {title or hosts[0] + ', ' + str(len(urls)) + ' pages'}",
        "",
        f"- Site: {', '.join(hosts)}",
        "- Author: the site's owner; no author is named on the pages",
        "- Published: not stated on the pages; they are reference pages that change without notice",
        f"- Retrieved: {datetime.date.today().isoformat()}, all parts",
        f"- Method: {len(fetched)} pages downloaded by `tools/article_capture.py --into` and written as {len(urls)} parts; {total_words} words, {number} numbered paragraphs.",
        "- Reading aid: the number in square brackets at the start of each paragraph was added at capture, for citing. The numbers run on from one part to the next. Headings are not numbered. A table row is one paragraph, with its cells separated by a vertical bar.",
        f"- Not captured: {total_images} image(s), each marked where it stood with its address; the pages' menus, forms and footers; anything a page loads only after a click."
        if total_images else "- Not captured: the pages' menus, forms and footers; anything a page loads only after a click.",
        "",
        "| Part | Page | Text taken from | Words | Paragraphs | URL |",
        "|---|---|---|---|---|---|",
    ]
    for letter, name, url, where, words, first, last, images, body in parts:
        header.append(f"| {letter} | {name.replace('|', '/')} | {where} | {words} | {first}–{last} | {url} |")
    header += ["", "Everything below this line is the extracted text, unedited apart from the part headings and the paragraph numbers.", "", "---", ""]
    out = "\n".join(header)
    for letter, name, url, where, words, first, last, images, body in parts:
        out += f"\n# Part {letter}. {name}\n\n- URL: {url}\n- Text taken from: {where}\n- Paragraphs {first}–{last}\n\n{body}\n"
    OUT.mkdir(parents=True, exist_ok=True)
    target.write_text(out, encoding="utf-8")
    return f"{slug}: {len(urls)} parts, {total_words} words, {number} paragraphs, {total_images} image(s) -> {target.relative_to(ROOT)}", 0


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
    where = taken_from(wanted)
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
    if args and args[0] == "--into":
        title = None
        if "--title" in args:
            at = args.index("--title")
            title = args[at + 1]
            del args[at:at + 2]
        if len(args) < 3 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args[1]):
            print(__doc__)
            return 2
        try:
            message, status = capture_into(args[1], args[2:], title)
        except Exception as error:
            message, status = f"{args[1]}: failed ({error}), nothing written", 1
        print(message)
        return status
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

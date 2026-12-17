import sys, re, html, pathlib
for p in sys.argv[1:]:
    t = pathlib.Path(p).read_text(errors="replace")
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    date = re.search(r'article:published_time" content="([^"]+)"', t)
    body = re.search(r'<section class="[^"]*(?:gh-content|post-content|post-full-content)[^"]*"[^>]*>(.*?)</section>', t, re.S)
    raw = body.group(1) if body else t
    imgs = len(re.findall(r"<img ", raw))
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = re.sub(r"\s+", " ", text).strip()
    gated = bool(re.search(r"gh-post-upgrade-cta|This post is for (paying )?subscribers", t))
    print(f"{p}: title={html.unescape(title.group(1)).strip() if title else None!r} date={date.group(1) if date else None} body_found={bool(body)} words={len(text.split())} images={imgs} gated={gated}")
    print("   ", text[:260])

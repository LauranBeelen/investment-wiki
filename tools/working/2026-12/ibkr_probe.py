import sys, re, pathlib, time
sys.path.insert(0, "/home/user/investment-wiki/tools")
import article_capture as ac
OUT = pathlib.Path("/tmp/claude-0/s/731405281177/scratchpad/ibkr")
for arg in sys.argv[1:]:
    url, name = arg.rsplit("=", 1)
    try:
        html = ac.fetch(url)
    except Exception as e:
        print(f"{name}: FAILED {e}"); continue
    (OUT / f"{name}.html").write_text(html, encoding="utf-8")
    page, wanted = ac.parse(url, html)
    body, n = ac.render(page.blocks)
    words = sum(len(t.split()) for k, t in page.blocks if k != "img")
    title = re.sub(r"\s+", " ", "".join(page.title_text)).strip()
    (OUT / f"{name}.txt").write_text(body, encoding="utf-8")
    print(f"{name}: html {len(html)//1000}k, wanted={wanted}, {words} words, {n} paras, title={title[:90]!r}")
    time.sleep(0.5)

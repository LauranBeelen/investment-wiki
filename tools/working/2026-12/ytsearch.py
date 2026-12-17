import sys, re, json, subprocess, urllib.parse
for qy in sys.argv[1:]:
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(qy)
    html = subprocess.run(["curl", "-s", "-L", "--max-time", "25", "-H", "Accept-Language: en-US,en;q=0.9", url], capture_output=True, text=True).stdout
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    print("==", qy)
    if not m:
        print("  no data", len(html)); continue
    data = json.loads(m.group(1))
    out = []
    def walk(o):
        if isinstance(o, dict):
            if "videoRenderer" in o:
                v = o["videoRenderer"]
                t = "".join(r.get("text", "") for r in v.get("title", {}).get("runs", []))
                ch = "".join(r.get("text", "") for r in v.get("ownerText", {}).get("runs", []))
                ln = v.get("lengthText", {}).get("simpleText", "")
                out.append((v.get("videoId"), ln, ch, t))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(data)
    for r in out[:7]:
        print("  ", " | ".join(str(x) for x in r))

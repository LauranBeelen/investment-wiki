import json, pathlib, re, sys, urllib.request

html = pathlib.Path(sys.argv[1]).read_text(errors="replace")
key = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', html).group(1)
ver = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html).group(1)
visitor = re.search(r'"visitorData":"([^"]+)"', html)
params = re.search(r'"getTranscriptEndpoint":\{"params":"([^"]+)"', html).group(1)
print("client version:", ver, "| params length:", len(params), "| visitorData:", bool(visitor))
body = {
    "context": {"client": {"clientName": "WEB", "clientVersion": ver, "hl": "en", "gl": "US",
                           **({"visitorData": visitor.group(1)} if visitor else {})}},
    "params": params,
}
req = urllib.request.Request(
    "https://www.youtube.com/youtubei/v1/get_transcript?prettyPrint=false",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json",
             "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
             "X-Youtube-Client-Name": "1", "X-Youtube-Client-Version": ver,
             "Origin": "https://www.youtube.com"},
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
        print("HTTP", r.status, "bytes", len(data))
        pathlib.Path(sys.argv[2]).write_bytes(data)
        d = json.loads(data)
        segs = re.findall(r'"transcriptSegmentRenderer"', data.decode(errors="replace"))
        print("segments:", len(segs))
        print("top-level keys:", list(d.keys()))
except urllib.error.HTTPError as e:
    print("HTTP error", e.code, e.read()[:400])

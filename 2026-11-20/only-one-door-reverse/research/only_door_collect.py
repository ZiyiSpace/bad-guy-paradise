import json
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, urlopen

chapter, bvid = sys.argv[1:3]
base = Path("/tmp")
def api(url):
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
        return json.load(r)
view = api(f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}")
data = view.get("data") or {}
pages = data.get("pages") or []
if view.get("code") != 0 or not pages:
    raise RuntimeError(str(view))
cid = pages[0]["cid"]
play = api(f"https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={cid}&qn=16&fnval=1")
durls = (play.get("data") or {}).get("durl") or []
if play.get("code") != 0 or not durls:
    raise RuntimeError(str(play))
urls = durls[0].get("backup_url") or [durls[0]["url"]]
output = base / f"only-door-ch{chapter}.mp4"
result = subprocess.run(["curl", "-fL", "--max-time", "100", "-sS", "-A", "Mozilla/5.0",
                         "-H", "Referer: https://www.bilibili.com/", urls[-1], "-o", str(output)],
                        capture_output=True, text=True)
print(result.returncode, result.stderr)
if result.returncode or not output.exists() or output.stat().st_size < 10000:
    raise RuntimeError("Recording retrieval failed")
metadata = {"bvid": bvid, "title": data.get("title"), "cid": cid,
            "pages": pages, "pubdate": data.get("pubdate"), "owner": data.get("owner"),
            "retrieved_at": "2026-11-20", "temporary_recording": str(output)}
(base / f"only-door-ch{chapter}-meta.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2))
print(metadata)

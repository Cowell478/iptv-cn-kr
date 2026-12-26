import concurrent.futures
import csv
import json
import subprocess
from pathlib import Path

def probe(row):
    country, key, name, url = row
    try:
        result = subprocess.run([
            "ffprobe", "-v", "error", "-rw_timeout", "8000000",
            "-select_streams", "v", "-read_intervals", "%+#12",
            "-show_frames", "-show_entries", "frame=width,height",
            "-of", "json", url
        ], capture_output=True, timeout=22, check=True)
        frames = json.loads(result.stdout)["frames"]
        width, height = max((f["width"], f["height"]) for f in frames)
    except (subprocess.SubprocessError, ValueError, KeyError):
        print(name, "未取得视频帧", flush=True)
        return
    print(name, width, height, flush=True)
    if width >= 1280 and height >= 720:
        group = "4K" if width >= 3840 and height >= 2160 else "高清"
        return f'#EXTINF:-1 tvg-id="{key}" group-title="{country} · {group}",{name} ({width}×{height})\n{url}\n'

with open("channels.tsv", encoding="utf-8") as source:
    rows = list(csv.reader(source, delimiter="\t"))
with concurrent.futures.ThreadPoolExecutor(6) as pool:
    entries = list(pool.map(probe, rows))
selected = {}
for row, entry in zip(rows, entries):
    if entry:
        selected.setdefault(row[1], entry)
if not all(any(country in entry for entry in selected.values()) for country in ("中国", "韩国")):
    raise SystemExit("至少一个地区无可用高清频道，保留上次结果")
Path("public").mkdir(exist_ok=True)
Path("public/live.m3u").write_text("#EXTM3U\n" + "".join(selected.values()), encoding="utf-8")

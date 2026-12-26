"""Build a separate playlist from locally tested sources."""
import concurrent.futures
import csv
import re
import subprocess
import time
from pathlib import Path


def check(row):
    country, key, name, url = row
    start = time.monotonic()
    try:
        result = subprocess.run([
            "ffmpeg", "-nostdin", "-loglevel", "error", "-progress", "pipe:1",
            "-i", url, "-map", "0:v:0", "-map", "0:a:0", "-t", "30",
            "-c", "copy", "-f", "null", "-"
        ], capture_output=True, text=True, timeout=48, check=True)
    except subprocess.SubprocessError:
        print(name, "超时或断流", flush=True)
        return
    elapsed = time.monotonic() - start
    times = re.findall(r"out_time_us=(\d+)", result.stdout)
    duration = int(times[-1]) / 1e6 if times else 0
    print(name, round(duration, 1), round(elapsed, 1), flush=True)
    if duration >= 29 and elapsed <= 40 and not result.stderr:
        entry = f'#EXTINF:-1 tvg-id="{key}" group-title="{country} · 流畅优选",{name}\n{url}\n'
        return country, entry


if __name__ == "__main__":
    with open("smooth.tsv", encoding="utf-8") as source:
        rows = list(csv.reader(source, delimiter="\t"))
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        results = [item for item in pool.map(check, rows) if item]
    if {country for country, entry in results} != {"中国", "韩国"}:
        raise SystemExit("至少一个地区未通过，保留上次列表")
    Path("public/smooth.m3u").write_text(
        "#EXTM3U\n" + "".join(entry for country, entry in results), encoding="utf-8"
    )

#!/usr/bin/env python3
"""Fresh feed sample for u-stephenc98-the-hundred-play-pitch-jam-03cea4bd (entry 2 rewrite)."""
import json, os, subprocess, concurrent.futures, random

creds = json.load(open(os.path.expanduser("~/.makefun/credentials")))
key = [k["key"] for k in creds["keys"].values()][0]
SLUG = "u-stephenc98-the-hundred-play-pitch-jam-03cea4bd"
BASE = "https://make.fun/api"
OUT = os.path.expanduser("~/workspace/makefun/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd-entry2")

def curl(url):
    r = subprocess.run(["curl", "-s", "-m", "60", "-H", f"x-api-key: {key}", url],
                       capture_output=True, text=True)
    return r.stdout

items = []
cursor = None
while len(items) < 300:
    url = f"{BASE}/competitions/{SLUG}/submissions?limit=100"
    if cursor:
        url += f"&cursor={cursor}"
    d = json.loads(curl(url))
    items.extend(d.get("items", []))
    cursor = d.get("next_cursor")
    print(f"page: total {len(items)}", flush=True)
    if not cursor:
        break
json.dump(items, open(f"{OUT}/feed-sample-v2-subs.json", "w"), indent=1)
print("submissions:", len(items))

random.seed(11)
sample = random.sample(items, min(100, len(items)))

def fetch_text(it):
    sid = it["id"]
    r = subprocess.run(["curl", "-s", "-m", "30", "-H", f"x-api-key: {key}",
                        f"{BASE}/submissions/{sid}/artifact.txt?phase=dev"],
                       capture_output=True, text=True)
    return sid, r.stdout

texts = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(fetch_text, it): it for it in sample}
    done = 0
    for f in concurrent.futures.as_completed(futs):
        sid, txt = f.result()
        texts[sid] = txt
        done += 1
        if done % 25 == 0:
            print(f"artifacts: {done}/{len(sample)}", flush=True)
json.dump(texts, open(f"{OUT}/feed-sample-v2.json", "w"), indent=1)
print("artifacts saved:", len(texts))

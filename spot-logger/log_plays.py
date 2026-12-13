"""Logs every play on WWO Radio's Live365 stream.

Reads Live365's public station feed (current track + last 8 plays) and appends
any play not already in data/plays.csv. Runs every 15 minutes from GitHub Actions.
"""
import csv, json, os, urllib.request

FEED = "https://api.live365.com/station/a08505"
LOG = os.path.join(os.path.dirname(__file__), "data", "plays.csv")
COLS = ["start_utc", "end_utc", "duration_sec", "title", "artist"]

def fetch():
    req = urllib.request.Request(FEED, headers={"User-Agent": "wwo-spot-logger"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def main():
    data = fetch()
    items = list(data.get("last-played") or [])
    cur = data.get("current-track")
    if cur:
        items.append(cur)
    seen = set()
    if os.path.exists(LOG):
        with open(LOG, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                seen.add((row["start_utc"], row["title"]))
    new = []
    for it in items:
        start = str(it.get("start") or "").strip()
        title = str(it.get("title") or "").strip()
        if not start or (start, title) in seen:
            continue
        seen.add((start, title))
        new.append({
            "start_utc": start,
            "end_utc": str(it.get("end") or "").strip(),
            "duration_sec": it.get("duration") or "",
            "title": title,
            "artist": str(it.get("artist") or "").strip(),
        })
    new.sort(key=lambda r: r["start_utc"])
    write_header = not os.path.exists(LOG)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        if write_header:
            w.writeheader()
        w.writerows(new)
    print(f"Logged {len(new)} new plays")

if __name__ == "__main__":
    main()

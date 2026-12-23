"""Print a competitor's longest-running Google ads, read from Google's Ads Transparency Center
through the Apify Actor johnveds15/ad-library-competitor-ads. Standard library only.

    APIFY_TOKEN=... python3 longest_running.py hubspot.com US 40
"""
import json
import os
import sys
import urllib.request

ACTOR = "johnveds15~ad-library-competitor-ads"


def fetch(competitor: str, region: str, limit: int) -> list[dict]:
    url = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"
    body = {"competitors": [competitor], "sources": ["google"], "googleRegion": region, "maxAdsPerSource": limit}
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": "Bearer " + os.environ["APIFY_TOKEN"],
                                          "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.load(resp)


def main() -> None:
    competitor = sys.argv[1] if len(sys.argv) > 1 else "hubspot.com"
    region = sys.argv[2] if len(sys.argv) > 2 else "US"
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    rows = [r for r in fetch(competitor, region, limit) if r.get("daysRunning") is not None]
    rows.sort(key=lambda r: r["daysRunning"], reverse=True)
    print(f"{len(rows)} ads read for {competitor} ({region})")
    for r in rows[:10]:
        print(f"{r['daysRunning']:>5} days  {r.get('format', '?'):<6} {r.get('advertiser', '?')}  {r.get('adUrl', '')}")


if __name__ == "__main__":
    main()

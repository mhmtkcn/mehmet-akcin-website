#!/usr/bin/env python3
"""Refresh public upstream PR data, never the private repositories of the author."""
import datetime as dt
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from content import upstream

def search(state):
    records = []
    token = os.environ.get("GITHUB_TOKEN", "")
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "mehmet-akcin-website"}
    if token:
        headers["Authorization"] = "Bearer " + token
    qualifier = "is:closed is:unmerged" if state == "closed" else f"is:{state}"
    query = f"is:pr {qualifier} is:public author:{upstream.OWNER} -user:{upstream.OWNER}"
    total = None
    for page in range(1, 11):
        params = urlencode({"q": query, "per_page": 100, "page": page, "sort": "created", "order": "asc"})
        with urlopen(Request("https://api.github.com/search/issues?" + params, headers=headers), timeout=30) as response:
            data = json.load(response)
        if data.get("incomplete_results") or data["total_count"] > 1000:
            raise RuntimeError("Incomplete GitHub search; preserving previous snapshot")
        if total is None:
            total = data["total_count"]
        elif total != data["total_count"]:
            raise RuntimeError("GitHub search changed during pagination; retry next run")
        for item in data["items"]:
            url = item["html_url"]
            upstream.repo(url)
            if item["user"]["login"].lower() != upstream.OWNER or "pull_request" not in item:
                raise RuntimeError("Unexpected search result")
            r = {"url": url, "opened": item["created_at"][:10]}
            if state == "merged":
                r["title"] = item["title"]
                r["merged"] = ((item.get("pull_request") or {}).get("merged_at") or item["closed_at"])[:10]
            records.append(r)
        if len(records) == total:
            return sorted(records, key=lambda r: r["url"].lower())
        if not data["items"] or len(records) > total:
            break
    raise RuntimeError("Could not fetch every matching public pull request")

def main():
    old = upstream.load()
    fresh = {"as_of": dt.datetime.now(dt.timezone.utc).date().isoformat(),
             "open": search("open"), "merged": search("merged"), "closed": search("closed")}
    def comparable(d, state):
        return sorted(d.get(state, []), key=lambda r: r["url"].lower())
    if all(comparable(old, s) == comparable(fresh, s) for s in upstream.STATES):
        print("Public contribution snapshot unchanged")
        return
    # Validate and fail closed: if a reviewed record disappears, keep the old snapshot.
    curated = (Path(__file__).resolve().parents[1] / "src/home/04-upstream.html").read_text(encoding="utf-8")
    upstream.extra_records(fresh, curated)
    candidate = upstream.SNAPSHOT.with_suffix(".tmp")
    candidate.write_text(json.dumps(fresh, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    try:
        upstream.load(candidate)
        candidate.replace(upstream.SNAPSHOT)
    finally:
        candidate.unlink(missing_ok=True)
    print("Updated public upstream snapshot")

if __name__ == "__main__":
    main()

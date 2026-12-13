"""Refresh the "updated" date of each tool in content/project-dates.json from its GitHub repository.

Run by hand before a release: python3 scripts/refresh_project_dates.py
It only moves dates forward and leaves tools that aren't on GitHub (or are sub-paths of a repo) alone.
Set GITHUB_TOKEN to avoid the anonymous rate limit.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DATES = ROOT / "content" / "project-dates.json"
LOCAL = ZoneInfo("America/New_York")


def latest_commit_day(owner, repo):
    import shutil, subprocess
    if shutil.which("gh"):  # uses the GitHub CLI's own login and network settings when available
        out = subprocess.run(["gh", "api", f"repos/{owner}/{repo}/commits?per_page=1", "--jq", ".[0].commit.committer.date"],
                             capture_output=True, text=True, timeout=30)
        if out.returncode == 0 and out.stdout.strip():
            stamp = out.stdout.strip()
            return dt.datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(LOCAL).date()
    with __import__("tempfile").TemporaryDirectory() as tmp:  # plain git works where the API is blocked
        out = subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout",
                              f"https://github.com/{owner}/{repo}.git", tmp], capture_output=True, text=True, timeout=120)
        if out.returncode == 0:
            stamp = subprocess.run(["git", "-C", tmp, "log", "-1", "--format=%cI"], capture_output=True, text=True).stdout.strip()
            if stamp:
                return dt.datetime.fromisoformat(stamp).astimezone(LOCAL).date()
    req = urllib.request.Request(f"https://api.github.com/repos/{owner}/{repo}/commits?per_page=1",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "mehmet.akcin.net"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as r:
        stamp = json.load(r)[0]["commit"]["committer"]["date"]
    return dt.datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(LOCAL).date()


def main():
    records = json.loads(DATES.read_text(encoding="utf-8"))
    changed = 0
    for key, rec in records.items():
        m = re.fullmatch(r"https://github\.com/([\w.-]+)/([\w.-]+)/?", rec.get("source", ""))
        if not m:
            continue
        try:
            day = latest_commit_day(*m.groups())
        except Exception as exc:  # network or rate limit: keep the reviewed date
            print(f"{key}: kept {rec['updated']} ({exc})", file=sys.stderr)
            continue
        print(f"{key}: latest commit {day}")
        if day.isoformat() > rec["updated"]:
            print(f"{key}: {rec['updated']} -> {day}")
            rec["updated"] = day.isoformat()
            changed += 1
    if changed:
        DATES.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{changed} date(s) updated")


if __name__ == "__main__":
    main()

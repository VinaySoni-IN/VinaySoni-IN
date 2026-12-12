#!/usr/bin/env python3
"""Refresh data/github.json from the public GitHub API.

    gh auth login          # once, or set GITHUB_TOKEN
    python3 tools/fetch-github.py

The site reads this file on first paint and then quietly re-fetches the same
public endpoints in the browser, so a stale file only ever means slightly old
numbers, never a broken page.
"""

import datetime
import json
import os
import subprocess
import sys
import urllib.request

OWNER = "VinaySoni-IN"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "github.json")

# Hand-written blurbs/keywords for the things I actually care about showcasing.
# Anything not listed here still shows up, described from GitHub itself.
CURATED = {
    "Aadeeksha-Management-Desk": {
        "role": "Android (Capacitor) + PWA",
        "tagline": "Institution desk for a coaching institute: swipe attendance, fees, invoices, reports and a read-only Students-Hub.",
        "highlights": [
            "Capacitor Android shell shipping the same build as an APK",
            "Offline-first localStorage workspace with manual Supabase backup",
            "Two installable apps: teacher desk and student hub",
        ],
        "stack": ["TypeScript", "React", "Capacitor", "PLpgSQL", "Supabase", "Vite"],
    },
    "Coaching-Sathi": {
        "role": "Open source · PWA",
        "tagline": "Offline-first coaching app: swipe attendance, monthly fees, WhatsApp reminders, Excel export and a Student Hub.",
        "highlights": [
            "Swipe attendance and fee ledger that work with the screen locked",
            "Invoices, receipts and xlsx reports generated on the phone",
            "Read-only Student Hub published from one magic link per student",
        ],
        "stack": ["TypeScript", "React", "PWA", "Supabase", "Vitest"],
    },
    "Collection-Sathi": {
        "role": "PWA + Android TWA",
        "tagline": "Group money collections with Cash + UPI split, proof photos, printable invoices and a saved UPI QR.",
        "highlights": [
            "Trusted Web Activity build for the Play-Store-style install",
            "UPI verification with payment-proof images archived locally",
            "Invoice PDF and WhatsApp share without a backend",
        ],
        "stack": ["HTML", "CSS", "JavaScript", "IndexedDB", "PWA", "TWA"],
    },
    "Notes-Sathi": {
        "role": "PWA",
        "tagline": "Mobile-first notes library: 24h story uploads, embedded PDF reader, bookmarks and semester onboarding.",
        "highlights": [
            "Pinch-zoom PDF viewer embedded in the page",
            "Instagram-style 24-hour stories for fresh uploads",
            "Live search across semesters, subjects and PYQs",
        ],
        "stack": ["HTML", "CSS", "JavaScript", "PDF.js", "PWA"],
    },
    "Docs-Notes-Sathi": {
        "role": "Landing page",
        "tagline": "GitHub-Pages landing page for Notes Sathi, shipped with only the final web assets.",
        "highlights": ["Relative-path assets, deployable anywhere", "Fast static page"],
        "stack": ["HTML", "CSS"],
    },
}


def gh(path, accept="application/vnd.github+json"):
    env = dict(os.environ)
    token = env.get("GITHUB_TOKEN")
    if not token:
        try:
            token = subprocess.check_output(["gh", "auth", "token"], text=True).strip()
        except Exception:
            token = None
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept": accept})
    if token:
        req.add_header("Authorization", "Bearer " + token)
    req.add_header("User-Agent", "vinaysoni-portfolio")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def graphql(query):
    token = os.environ.get("GITHUB_TOKEN") or subprocess.check_output(
        ["gh", "auth", "token"], text=True).strip()
    body = json.dumps({"query": query}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body,
                                 headers={"Authorization": "Bearer " + token,
                                          "Content-Type": "application/json",
                                          "User-Agent": "vinaysoni-portfolio"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    user = gh("/users/" + OWNER)
    repos = gh(f"/users/{OWNER}/repos?per_page=100&sort=pushed")
    events = gh(f"/users/{OWNER}/events/public?per_page=100")

    out_repos = []
    for r in repos:
        if r["name"] == OWNER:  # the profile repo itself
            continue
        langs = gh(f"/repos/{OWNER}/{r['name']}/languages") if r["size"] else {}
        total = sum(langs.values()) or 1
        languages = [
            {"name": k, "pct": round(v * 100 / total)}
            for k, v in sorted(langs.items(), key=lambda kv: -kv[1])
        ]
        commits = gh(f"/repos/{OWNER}/{r['name']}/commits?per_page=1")
        last_commit = commits[0]["commit"]["committer"]["date"] if commits else r["pushed_at"]
        curated = CURATED.get(r["name"], {})
        out_repos.append({
            "name": r["name"],
            "description": (r["description"] or "").strip(),
            "url": r["html_url"],
            "homepage": r["homepage"] or "",
            "language": r["language"],
            "languages": languages,
            "stars": r["stargazers_count"],
            "forks": r["forks_count"],
            "topics": r["topics"],
            "sizeKb": r["size"],
            "fork": r["fork"],
            "updated": r["pushed_at"],
            "lastCommit": last_commit,
            "role": curated.get("role", ""),
            "tagline": curated.get("tagline", ""),
            "highlights": curated.get("highlights", []),
            "stack": curated.get("stack", []),
        })

    # Commit calendar from the last 100 public events, enough for a heatmap feel.
    days = {}
    for e in events:
        day = e["created_at"][:10]
        days[day] = days.get(day, 0) + 1
    today = datetime.date.today()
    activity = []
    for i in range(27, -1, -1):
        d = (today - datetime.timedelta(days=i)).isoformat()
        activity.append({"date": d, "count": days.get(d, 0)})

    payload = {
        "generated": datetime.datetime.now(datetime.timezone.utc)
                     .replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "user": {
            "login": user["login"],
            "name": user["name"],
            "bio": user["bio"],
            "company": user["company"],
            "location": user["location"],
            "blog": user["blog"],
            "joined": user["created_at"],
            "repos": user["public_repos"],
            "followers": user["followers"],
            "following": user["following"],
            "avatar": user["avatar_url"],
            "url": user["html_url"],
        },
        "repos": out_repos,
        "activity": activity,
        "totals": {
            "repos": len(out_repos),
            "languages": len({l["name"] for r in out_repos for l in r["languages"]}),
            "events": len(events),
        },
    }

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"wrote {OUT}: {len(out_repos)} repos, {len(events)} events")


if __name__ == "__main__":
    sys.exit(main())

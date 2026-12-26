"""Candidates for the daily digest: today's trending repos, popular repos
created in the last 7 days, and new repos on your own topics.

Reads public pages and APIs only. No sign-in, standard library only.

    python tools/radar.py              list candidates as JSON
    python tools/radar.py owner/repo   key facts and the start of its README

Topics go in topics.txt, next to this file.
"""
import concurrent.futures as cf
import datetime as dt
import html
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
REPORTS = HERE.parent / "digests"
TOPICS = HERE / "topics.txt"
MAX_TOPICS = 6  # GitHub allows only a few searches a minute without sign-in
UA = {"User-Agent": "Mozilla/5.0 (compatible; repo-radar)"}
API = "https://api.github.com"
# Rough filter for adult, cracking and attack projects; the AI judges the rest
BAD = re.compile(r"uncensored|nsfw|porn|hentai|girlfriend|jailbreak|18\+|破甲|破解|\bcrack|exploit|CVE-\d|pentest|渗透", re.I)


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def topics():
    """Read "name | search words" lines. Return (usable topics, problem lines)."""
    good, bad = {}, {}
    if not TOPICS.exists():
        return good, {"topics.txt": "file not found"}
    for line in TOPICS.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, _, query = (x.strip() for x in line.replace("｜", "|").partition("|"))
        if not name or not query:
            bad[line] = "expected: name | search words"
        elif len(good) >= MAX_TOPICS:
            bad[name] = f"only {MAX_TOPICS} topics allowed, this one was not searched"
        else:
            good[name] = query
    return good, bad


def seen(days=14):
    """Repos recommended in the last `days` days. Today is left out so reruns work."""
    out = set()
    today = dt.date.today()
    for f in REPORTS.glob("digest_*.md"):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if not m:
            continue
        age = (today - dt.date.fromisoformat(m.group(1))).days
        if 0 < age <= days:
            text = f.read_text(encoding="utf-8", errors="replace")
            out |= {x.lower().rstrip(".") for x in re.findall(r"github\.com/([\w.-]+/[\w.-]+)", text)}
    return out


def trending():
    page = get("https://github.com/trending?since=daily")
    items = []
    for block in re.findall(r'<article class="Box-row">(.*?)</article>', page, re.S):
        m = re.search(r'<h2[^>]*>\s*<a[^>]*href="/([^"]+)"', block, re.S)
        if not m:
            continue
        d = re.search(r'<p class="[^"]*col-9[^"]*">(.*?)</p>', block, re.S)
        g = re.search(r"([\d,]+)\s+stars? today", block)
        s = re.search(r'/stargazers"[^>]*>(.*?)</a>', block, re.S)
        total = re.sub(r"<[^>]+>|[\s,]", "", s.group(1)) if s else ""
        items.append({
            "repo": m.group(1).strip(),
            "desc": html.unescape(re.sub(r"<[^>]+>", "", d.group(1)).strip()) if d else "",
            "stars": int(total) if total.isdigit() else None,
            "stars_today": int(g.group(1).replace(",", "")) if g else None,
        })
    if not items:
        raise RuntimeError("trending page loaded but no repos were found; its layout may have changed")
    return items


def raw_search(query, n):
    q = urllib.parse.quote(query)
    return json.loads(get(f"{API}/search/repositories?q={q}&sort=stars&order=desc&per_page={n}"))["items"]


def search(query, n):
    return [{
        "repo": r["full_name"],
        "desc": r["description"] or "",
        "stars": r["stargazers_count"],
        "created": r["created_at"][:10],
        "open_issues": r["open_issues_count"],
        "license": (r["license"] or {}).get("spdx_id"),
    } for r in raw_search(query, n)]


def overview():
    week = (dt.date.today() - dt.timedelta(days=7)).isoformat()
    month = (dt.date.today() - dt.timedelta(days=30)).isoformat()
    mine, errors = topics()
    jobs = {
        "trending_today": trending,
        "new_last_7_days": lambda: search(f"created:>{week}", 25),
    }
    for name, query in mine.items():
        jobs[f"new_last_30_days: {name}"] = lambda q=query: search(f"{q} in:name,description,topics created:>{month}", 8)
    old = seen()
    out = {"date": dt.date.today().isoformat()}
    if not mine:
        out["note"] = "topics.txt is empty, so these are only generally popular repos"
    with cf.ThreadPoolExecutor(4) as ex:
        futures = {k: ex.submit(f) for k, f in jobs.items()}
        for k, f in futures.items():
            try:
                out[k] = [x for x in f.result() if x["repo"].lower() not in old and not BAD.search(x["repo"] + " " + x["desc"])]
            except Exception as e:
                errors[k] = str(e)
    out["failed"] = errors
    return out


def detail(repo):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise SystemExit("expected owner/repo")
    try:
        try:
            r = json.loads(get(f"{API}/repos/{repo}"))
        except Exception:
            # Some cloud environments allow only the search API
            r = raw_search(f"repo:{repo}", 1)[0]
    except Exception as e:
        return {"repo": repo, "failed": str(e)}
    info = {
        "repo": r["full_name"], "stars": r["stargazers_count"], "forks": r["forks_count"],
        "open_issues": r["open_issues_count"], "created": r["created_at"][:10],
        "pushed": r["pushed_at"][:10], "license": (r["license"] or {}).get("spdx_id"),
        "owner_type": r["owner"]["type"], "language": r["language"],
    }
    try:
        try:
            text = get(f"{API}/repos/{repo}/readme", {"Accept": "application/vnd.github.raw+json"})
        except Exception:
            text = get(f"https://raw.githubusercontent.com/{repo}/HEAD/README.md")
        info["readme"] = text[:5000]
    except Exception as e:
        info["readme"] = f"could not read the README: {e}"
    return info


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    repos = sys.argv[1:]
    result = overview() if not repos else [detail(x) for x in repos]
    print(json.dumps(result, ensure_ascii=False, indent=1))

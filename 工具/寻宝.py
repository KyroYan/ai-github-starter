"""寻宝日报的候选清单：GitHub 今日热门榜、最近 7 天新建的高星项目，以及你关心的主题。

只读公开网页和公开接口，不需要登录，只用 Python 标准库。
用法：python 工具/寻宝.py              输出候选清单（JSON）
      python 工具/寻宝.py 作者/项目    输出该项目的说明书开头和体检信息
主题写在同一文件夹的“我的主题.txt”里。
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
REPORTS = HERE.parent / "日报"
TOPICS = HERE / "我的主题.txt"
MAX_TOPICS = 6  # 未登录时 GitHub 每分钟只允许少量搜索，留一点余量
UA = {"User-Agent": "Mozilla/5.0 (compatible; repo-radar)"}
API = "https://api.github.com"
# 成人、破解和攻击类先粗筛掉，剩下的由写日报的 AI 再判断
BAD = re.compile(r"uncensored|nsfw|porn|hentai|girlfriend|jailbreak|18\+|破甲|破解|\bcrack|exploit|CVE-\d|pentest|渗透", re.I)


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "replace")


def topics():
    """读出“名称 | 搜索词”，返回（可用的主题，有问题的行）。"""
    good, bad = {}, {}
    if not TOPICS.exists():
        return good, {"我的主题.txt": "找不到这个文件"}
    for line in TOPICS.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, _, query = (x.strip() for x in line.replace("｜", "|").partition("|"))
        if not name or not query:
            bad[line] = "格式应为：名称 | 英文搜索词"
        elif len(good) >= MAX_TOPICS:
            bad[name] = f"最多 {MAX_TOPICS} 个主题，这个没有搜索"
        else:
            good[name] = query
    return good, bad


def seen(days=14):
    """最近 days 天日报里推荐过的项目，用来去重。今天的不算，方便重跑。"""
    out = set()
    today = dt.date.today()
    for f in REPORTS.glob("日报_*.md"):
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
        raise RuntimeError("热门榜页面读到了，但没有解析出项目，可能是网页改版")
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
        "今日热门榜": trending,
        "近7天新建": lambda: search(f"created:>{week}", 25),
    }
    for name, query in mine.items():
        jobs[f"近30天新建_{name}"] = lambda q=query: search(f"{q} in:name,description,topics created:>{month}", 8)
    old = seen()
    out = {"日期": dt.date.today().isoformat()}
    if not mine:
        out["提醒"] = "还没有填写我的主题.txt，这次只有大众热门项目"
    with cf.ThreadPoolExecutor(4) as ex:
        futures = {k: ex.submit(f) for k, f in jobs.items()}
        for k, f in futures.items():
            try:
                out[k] = [x for x in f.result() if x["repo"].lower() not in old and not BAD.search(x["repo"] + " " + x["desc"])]
            except Exception as e:
                errors[k] = str(e)
    out["读取失败"] = errors
    return out


def detail(repo):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise SystemExit("格式应为 作者/项目")
    try:
        try:
            r = json.loads(get(f"{API}/repos/{repo}"))
        except Exception:
            # 有些云端环境只放行搜索接口，换一条路再试
            r = raw_search(f"repo:{repo}", 1)[0]
    except Exception as e:
        return {"repo": repo, "读取失败": str(e)}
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
        info["readme"] = f"读不到说明书：{e}"
    return info


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    repos = sys.argv[1:]
    result = overview() if not repos else [detail(x) for x in repos]
    print(json.dumps(result, ensure_ascii=False, indent=1))

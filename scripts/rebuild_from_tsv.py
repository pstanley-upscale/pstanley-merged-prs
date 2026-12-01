#!/usr/bin/env python3
import csv, json, re, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

tsv, root = Path(sys.argv[1]), Path(sys.argv[2])
rows = []
for line in tsv.read_text().splitlines():
    repo, number, title, closed_at, url = line.split("\t")[:5]
    rows.append({
        "repo": repo,
        "number": int(number),
        "title": title,
        "merged_at": closed_at,
        "url": url,
        "tickets": re.findall(r"UPSW-\d+", title),
    })
rows.sort(key=lambda r: r["merged_at"] or "", reverse=True)
(root / "data").mkdir(exist_ok=True)
payload = {
    "author": "pstanley-upscale",
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "total_merged": len(rows),
    "pull_requests": rows,
}
(root / "data" / "merged_prs.json").write_text(json.dumps(payload, indent=2) + "\n")
with (root / "data" / "merged_prs.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["merged_at", "repo", "number", "title", "url", "tickets"])
    w.writeheader()
    for r in rows:
        w.writerow({**{k: r[k] for k in ["merged_at", "repo", "number", "title", "url"]}, "tickets": ",".join(r["tickets"])})

def human(title: str) -> str:
    t = re.sub(r"^\[UPSW-\d+[^\]]*\]\s*", "", title)
    t = re.sub(r"^(fix|feat|chore|test|docs|refactor)(\([^)]*\))?:\s*", "", t, flags=re.I)
    t = re.sub(r"^UPSW-\d+:\s*", "", t)
    return t.strip()

by_month = defaultdict(list)
by_repo = defaultdict(list)
for r in rows:
    by_month[(r["merged_at"] or "")[:7]].append(r)
    by_repo[r["repo"]].append(r)

j = [
    "# Contribution journal", "",
    "Chronological log of **merged** pull requests I authored.",
    "Entries stand alone for readers without Upscale GitHub access.",
    "",
    "Colleagues with Upscale access: full PR URLs are in [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).",
    "",
    "Format: `YYYY-MM-DD` · `repo` · what shipped", "",
]
for month in sorted(by_month.keys(), reverse=True):
    items = by_month[month]
    j += [f"## {month} ({len(items)} merges)", ""]
    for r in items:
        j.append(f"- **{(r['merged_at'] or '')[:10]}** · `{r['repo'].split('/')[-1]}` · {human(r['title'])}")
    j.append("")
(root / "JOURNAL.md").write_text("\n".join(j) + "\n")

m = [
    "# Merged pull requests (by repository)", "",
    "Same set as [JOURNAL.md](./JOURNAL.md), grouped by repo. Titles only —",
    "no private links here.", "",
    f"Author: pstanley-upscale · Total: **{len(rows)}** merged PRs", "",
    "Colleagues: clickable Upscale PR URLs in [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).", "",
]
for repo in sorted(by_repo, key=lambda k: (-len(by_repo[k]), k)):
    items = by_repo[repo]
    m += [f"## {repo} ({len(items)})", ""]
    for r in items:
        m.append(f"- {(r['merged_at'] or '')[:10]} — #{r['number']} {human(r['title'])}")
    m.append("")
(root / "MERGED_PRS.md").write_text("\n".join(m) + "\n")

p = [
    "# Private PR links (Upscale colleagues)", "",
    "Clickable links into private `upscale-ai-network/*` PRs. Requires an Upscale",
    "GitHub account; otherwise these URLs 404.",
    "",
    "For a public-facing narrative without links, use [JOURNAL.md](./JOURNAL.md).",
    "",
    f"Total: **{len(rows)}** links", "",
]
for month in sorted(by_month.keys(), reverse=True):
    p += [f"## {month}", ""]
    for r in by_month[month]:
        day = (r["merged_at"] or "")[:10]
        short = r["repo"].split("/")[-1]
        p.append(f"- {day} · `{short}#{r['number']}` · [{human(r['title'])}]({r['url']})")
    p.append("")
(root / "PRIVATE_LINKS.md").write_text("\n".join(p) + "\n")
print(f"Refreshed {len(rows)} merged PRs")

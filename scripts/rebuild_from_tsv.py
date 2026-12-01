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
by = defaultdict(list)
for r in rows:
    by[r["repo"]].append(r)
lines = ["# Merged pull requests", "", "Author: [`pstanley-upscale`](https://github.com/pstanley-upscale)", f"Total: **{len(rows)}** merged PRs", ""]
for repo in sorted(by, key=lambda k: (-len(by[k]), k)):
    lines += [f"## {repo} ({len(by[repo])})", ""]
    for r in by[repo]:
        lines.append(f"- {(r['merged_at'] or '')[:10]} — [#{r['number']}]({r['url']}) {r['title']}")
    lines.append("")
(root / "MERGED_PRS.md").write_text("\n".join(lines) + "\n")
print(f"Refreshed {len(rows)} merged PRs")

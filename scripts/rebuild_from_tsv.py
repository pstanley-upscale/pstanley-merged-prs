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

def public_blurb(title: str) -> str:
    t = title.lower()
    rules = [
        (r"wred|ecn|watermark|buffer|pg |priority.?group|headroom|sdk buffer|asic buffer",
         "QoS / buffer / watermark CLI and observability"),
        (r"roce|pfc|pfc_enable", "RoCE / PFC configuration and status"),
        (r"ars|arn|adaptive|ecmp|hash seed|load.?balance|fg.?ecmp",
         "Adaptive routing / ECMP load-balance CLI"),
        (r"forwarding.?mode", "Forwarding-mode show / state reporting"),
        (r"translib|yang|cvl|write.?engine|override target", "Validated config write path"),
        (r"alias|help string|industry|switchport.*help", "Operator CLI UX / messaging"),
        (r"cable.?length|mtu|fec|breakout|interface|port", "Interface / port configuration CLI"),
        (r"qos|shape|police|scheduler|queue|tc/", "QoS policy / shaping CLI"),
        (r"counter|flex.?counter|poll.?interval", "Hardware counter / polling defaults"),
        (r"test|usystest|skip arn", "System / lab test coverage"),
        (r"docker|syncd|image|install|host helper|packag", "Platform packaging / host helpers"),
        (r"ga.?block|feature.?gate|ga ", "Feature gating / GA readiness"),
        (r"running.?config|round.?trip", "Running-config round-trip / show consistency"),
    ]
    for pat, blurb in rules:
        if re.search(pat, t):
            return blurb
    return "CLI / platform reliability fix"

def repo_public(repo: str) -> str:
    short = repo.split("/")[-1].lower()
    return {
        "ucli": "switch CLI",
        "skyos": "network OS / platform",
        "usystest": "system tests",
        "sonic-mgmt-common": "mgmt / models",
        "sonic-swss": "switch state services",
        "sonic-mgmt-framework": "mgmt framework",
        "sonic-load-balancing": "load balancing",
    }.get(short, "supporting")

def human(title: str) -> str:
    t = re.sub(r"^\[UPSW-\d+[^\]]*\]\s*", "", title)
    t = re.sub(r"^(fix|feat|chore|test|docs|refactor)(\([^)]*\))?:\s*", "", t, flags=re.I)
    t = re.sub(r"^UPSW-\d+:\s*", "", t)
    return t.strip()

(root / "data").mkdir(exist_ok=True)
(root / "data" / "private").mkdir(exist_ok=True)
(root / "data" / "private" / "merged_prs_raw.json").write_text(
    json.dumps({"generated_at": datetime.now(timezone.utc).isoformat(), "pull_requests": rows}, indent=2) + "\n"
)

public_rows = [
    {"merged_at": r["merged_at"], "area": repo_public(r["repo"]), "theme": public_blurb(r["title"])}
    for r in rows
]
payload = {
    "author": "pstanley-upscale",
    "note": "High-level public export only. Full PR metadata for Upscale colleagues is in PRIVATE_LINKS.md",
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "total_merged": len(public_rows),
    "pull_requests": public_rows,
}
(root / "data" / "merged_prs.json").write_text(json.dumps(payload, indent=2) + "\n")
with (root / "data" / "merged_prs.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["merged_at", "area", "theme"])
    w.writeheader()
    w.writerows(public_rows)

by_month = defaultdict(list)
by_area = defaultdict(list)
for r in rows:
    by_month[(r["merged_at"] or "")[:7]].append(r)
    by_area[repo_public(r["repo"])].append(r)

j = [
    "# Contribution journal", "",
    "Chronological log of **merged** work, described at a high level for a",
    "public audience. Implementation detail lives in private repos.", "",
    "Upscale colleagues: real PR titles and links in [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).", "",
    "Format: `YYYY-MM-DD` · area · theme", "",
]
for month in sorted(by_month.keys(), reverse=True):
    items = by_month[month]
    j += [f"## {month} ({len(items)} merges)", ""]
    for r in items:
        j.append(f"- **{(r['merged_at'] or '')[:10]}** · {repo_public(r['repo'])} · {public_blurb(r['title'])}")
    j.append("")
(root / "JOURNAL.md").write_text("\n".join(j) + "\n")

m = [
    "# Merged work (by area)", "",
    "Same set as [JOURNAL.md](./JOURNAL.md), grouped by area. High-level only.", "",
    f"Author: pstanley-upscale · Total: **{len(rows)}** merged PRs", "",
    "Upscale colleagues: [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).", "",
]
for area in sorted(by_area, key=lambda k: (-len(by_area[k]), k)):
    items = by_area[area]
    m += [f"## {area} ({len(items)})", ""]
    for r in items:
        m.append(f"- {(r['merged_at'] or '')[:10]} — {public_blurb(r['title'])}")
    m.append("")
(root / "MERGED_PRS.md").write_text("\n".join(m) + "\n")

p = [
    "# Private PR links (Upscale colleagues)", "",
    "Full titles and clickable links into private Upscale repos. Requires an",
    "Upscale GitHub account.", "",
    "Public (generalized) journal: [JOURNAL.md](./JOURNAL.md).", "",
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
print(f"Refreshed {len(rows)} merged PRs (public blurbs + private links)")

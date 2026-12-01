# Engineering journal — Philly Stanley (`pstanley-upscale`)

A public log of software I shipped while building **network OS / switch CLI**
software at Upscale (SONiC-based SkyOS, Spectrum-class hardware).

Most of the underlying GitHub repos are private. This site is meant to stand
alone: titles and themes describe the work even when PR links are not
clickable without Upscale access.

| | |
|---|---|
| GitHub | [@pstanley-upscale](https://github.com/pstanley-upscale) |
| Merged PRs (authored) | **58** |
| Window covered | **2026-09 → 2026-12** (and growing) |
| Primary stack | Rust (`uclid` handlers), Python CLI scripts, SONiC / Redis CONFIG+STATE DB, YANG/CVL, KLISH command tree, lab verification on Vega/Spectrum-4 |

## What I work on

I ship operator-facing CLI and the plumbing underneath it: correctness of
config writes, truthful `show` output, QoS / RoCE / adaptive-routing behavior
on real ASICs, and the validation path (Translib / CVL / gNMI) so bad config
fails closed instead of silently lying.

Typical loop: reproduce on a DUT → fix Rust and/or Python → unit + gate tests →
hotpatch / lab proof → merge.

## Themes (by PR title clustering)

| Theme | Approx. share of merges | Examples of problems solved |
|---|---:|---|
| QoS, buffers, WRED/ECN, watermarks | high | Wrong clear/load messaging, watermark clears that no-op’d, buffer/headroom display aligned with orchagent |
| CLI / industry UX | high | Port aliases in operator messages, help text, show/config parity |
| Interfaces / ports | medium | Breakout, FEC/MTU-adjacent CLI, interface-facing QoS |
| Write path / YANG / Translib | medium | Route RoCE override targets through validated writes instead of raw Redis |
| Adaptive routing (ARS/ARN) / ECMP | medium | Load-balance / ARS CLI and show consistency with feature gates |
| RoCE | medium | Template/PFC persistence, override bookkeeping vs modeled tables |
| Platform / system / tests | ongoing | Forwarding-mode show vs STATE_DB contract, system tests, image tooling |

Exact per-PR listing: [JOURNAL.md](./JOURNAL.md) (chronological) and
[MERGED_PRS.md](./MERGED_PRS.md) (by repository).
Upscale colleagues: [PRIVATE_LINKS.md](./PRIVATE_LINKS.md) has the real PR URLs.

## Repositories touched

| Repository | Role in the stack | Merged PRs |
|---|---|---:|
| `ucli` | Industry CLI (KLISH + Rust `uclid` + Python scripts) | 40 |
| `SkyOS` | Build / packaging / platform integration | 6 |
| `usystest` | System / QoS lab tests | 5 |
| `sonic-mgmt-common` | Management / YANG-adjacent shared code | 3 |
| `sonic-swss` | Orchagent / switch state service | 2 |
| Other (mgmt, load-balancing) | Supporting | 2 |

## How to read this as an outsider

1. Skim **Themes** above for the problem domains.
2. Open [JOURNAL.md](./JOURNAL.md) and read recent months top-down — each line
   is a shipped change described in plain language from the PR title.
3. Employers/outsiders: stay on the journal — titles carry the story.
   Upscale colleagues who want the actual PRs: [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).

## Data & refresh

Machine-readable export of the same set:

- [data/merged_prs.json](./data/merged_prs.json)
- [data/merged_prs.csv](./data/merged_prs.csv)

```bash
./scripts/refresh.sh   # re-query GitHub; rebuild lists (keeps this README)
```

Source query: `author:pstanley-upscale is:pr is:merged`.

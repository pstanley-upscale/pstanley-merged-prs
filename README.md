# Engineering journal — Philly Stanley (`pstanley-upscale`)

Public log of software I shipped while building **operator-facing switch CLI**
and related networking software at Upscale. Most underlying repos are private.

| | |
|---|---|
| GitHub | [@pstanley-upscale](https://github.com/pstanley-upscale) |
| Merged PRs (authored) | **58** |
| Window covered | **2026-09 → 2026-12** (and growing) |
| Focus | Network OS CLI, config correctness, QoS / RoCE-adjacent features, lab-proven fixes |

## What I work on

I work on the CLI operators use to configure and inspect switches, plus the
plumbing that keeps those commands honest: config that writes safely, `show`
output that matches device state, and tests that catch regressions before merge.

Typical loop: reproduce on hardware → fix → automated tests → lab check → merge.

## Themes

| Theme | Approx. share |
|---|---:|
| QoS, buffers, watermarks | high |
| CLI / operator UX | high |
| Interfaces / ports | medium |
| Safe config writes / models | medium |
| Adaptive routing / ECMP | medium |
| RoCE / PFC | medium |
| Platform / system tests | ongoing |

## Areas touched

| Area | Merged PRs |
|---|---:|
| Switch CLI | 40 |
| Network OS / platform | 6 |
| System tests | 5 |
| Mgmt / models | 3 |
| Switch state services | 2 |
| Other supporting | 2 |

Work log (outcome blurbs): [JOURNAL.md](./JOURNAL.md).
Upscale colleagues: [PRIVATE_LINKS.md](./PRIVATE_LINKS.md) has the real PR URLs.

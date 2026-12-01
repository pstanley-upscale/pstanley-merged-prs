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

## Where the work landed

**Most of it**
- **Traffic management** — queues, buffers, watermarks, and the show/clear paths operators rely on when something looks wrong
- **CLI that feels finished** — clearer messages, better help, names operators actually use, commands that round-trip through running-config

**Also a lot of**
- **Ports & interfaces** — cable length, MTU, and interface-facing QoS so the box and the CLI agree
- **Safe writes** — config changes that validate before they stick, instead of silent or partial applies
- **Smarter multipath** — adaptive / ECMP load-balance enablement, defaults, and show consistency
- **Lossless / RDMA-adjacent** — RoCE status, PFC persistence, and warnings scoped to what the box actually manages

**And keeping it honest**
- **Lab & platform** — system tests and packaging so fixes stay fixed on real hardware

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

# Engineering journal — Philly Stanley (`pstanley-upscale`)

Public log of software I shipped while building **operator-facing switch CLI**
and related networking software at Upscale. Most underlying repos are private.

| | |
|---|---|
| GitHub | [@pstanley-upscale](https://github.com/pstanley-upscale) |
| Merged PRs (authored) | **59** |
| Window covered | **2026-09 → 2026-12** (and growing) |
| Focus | Network OS CLI, config correctness, QoS / RoCE-adjacent features, lab-proven fixes |

## What I work on

I work on the CLI operators use to configure and inspect switches, plus the
plumbing that keeps those commands honest: config that writes safely, `show`
output that matches device state, and tests that catch regressions before merge.

Typical loop: reproduce on hardware → fix → automated tests → lab check → merge.

## Focus areas

**Primary**
- **Traffic management** — queue, buffer, and watermark configuration and observability
- **Operator CLI** — messaging, help text, industry-standard naming, and running-config round-trip

**Secondary**
- **Interfaces** — cable length, MTU, and interface-scoped QoS consistency
- **Config integrity** — validated writes that reject incomplete or invalid updates before apply
- **Multipath / ECMP** — adaptive load-balance controls, defaults, and show parity
- **RoCE / PFC** — status reporting, PFC persistence, and scoped operational warnings

**Supporting**
- **Platform & verification** — system tests and packaging to confirm fixes on hardware

## Areas touched

| Area | Merged PRs |
|---|---:|
| Switch CLI | 41 |
| Network OS / platform | 6 |
| System tests | 5 |
| Mgmt / models | 3 |
| Switch state services | 2 |
| Other supporting | 2 |

Upscale colleagues: [PRIVATE_LINKS.md](./PRIVATE_LINKS.md) has the real PR URLs.

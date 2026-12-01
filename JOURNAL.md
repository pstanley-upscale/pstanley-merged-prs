# Contribution journal

Short outcomes from merged work (high-level, public). Dates are merge dates.
Upscale colleagues: full PR links in [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).

## 2026-12

- **2026-12-01** — Moved a config override onto the validated write path so bad values fail closed
- **2026-12-01** — Extended QoS lab tests to assert no unexpected drops under ECN

## 2026-11

- **2026-11-30** — Made QoS clear/load messages use operator-facing port names
- **2026-11-30** — Fixed all-ports queue watermark clear so it actually clears
- **2026-11-30** — Documented cable-length max in CLI help
- **2026-11-27** — Made PFC-disable from a template persist correctly across apply
- **2026-11-26** — Added per-port buffer dump helpers for lab debugging
- **2026-11-25** — Stopped shaping writes from inventing a matching CIR when only PIR was set
- **2026-11-25** — Required an explicit port on buffer pool/statistics show commands
- **2026-11-24** — Shipped buffer-digest show plus the host helper it needs
- **2026-11-24** — Deferred an unfinished adaptive-routing path to silence noisy daemon errors
- **2026-11-24** — Cleared hardware counter intervals through the modeled default path
- **2026-11-24** — Restored platform default ECMP hash seed on `no` form
- **2026-11-19** — Hid priority-group columns the hardware does not export
- **2026-11-19** — Aligned counter poll-interval defaults with the dataplane agent
- **2026-11-19** — Raised default port MTU to 9216 (platform)
- **2026-11-18** — Skipped lab tests for a deferred adaptive-routing feature
- **2026-11-18** — Surfaced live QoS map tables in RoCE status output
- **2026-11-17** — Raised default dataplane MTU to 9216 (switch services)
- **2026-11-17** — Tightened cable-length max from 10 km to 1 km
- **2026-11-16** — Restored cable-length CLI round-trip (config ↔ show)
- **2026-11-13** — Aligned QoS TC/queue model ranges with what the CLI accepts
- **2026-11-12** — Exposed switchport commands in interface help
- **2026-11-12** — Fixed QoS shape/police partial writes and correct CLI exit status
- **2026-11-12** — Added a modeled RPC to clear queue watermarks
- **2026-11-11** — Scoped interface-range QoS load/clear to member ports only
- **2026-11-11** — Rejected out-of-range scheduler weights at the CLI
- **2026-11-10** — Clarified RoCE status when applied mode is empty
- **2026-11-10** — Raised default dataplane MTU to 9216 (CLI side)
- **2026-11-09** — Showed scheduler and buffer profile from queue/PG config
- **2026-11-09** — Scoped RoCE MTU warnings to managed ports only
- **2026-11-06** — Added live queue transmit rates (same idea as interface rates)
- **2026-11-05** — Hardened ECMP-type config checks on the NBI write branch
- **2026-11-04** — Rejected incomplete WRED profile binds before they hit the device
- **2026-11-04** — Required explicit per-color WRED enable alongside color thresholds

## 2026-10

- **2026-10-30** — Required spaced Ethernet id syntax on buffer show filters
- **2026-10-30** — Returned a clean JSON error when config storage is unreachable
- **2026-10-30** — Added CLI for buffer port profile-list configuration
- **2026-10-26** — Added a dual-faceplate adaptive-routing hash-collision lab case
- **2026-10-24** — Added force enable/disable for adaptive load-balance
- **2026-10-24** — Skipped IP-IP DSCP mapping tests when decap is unavailable
- **2026-10-23** — Relabeled ETS share column as Weight for operator clarity
- **2026-10-23** — Added clear priority-group counters
- **2026-10-23** — Included per-queue tables in all-interfaces JSON output
- **2026-10-23** — Allowed in-place WRED profile color field edits
- **2026-10-23** — Closed route-map running-config stanzas with `exit` for paste-back
- **2026-10-20** — Fixed egress buffer pool discovery in an SDK probe
- **2026-10-20** — Added WRED color enable toggle on existing profiles
- **2026-10-20** — Removed a day-0 ACL that incorrectly sprayed adaptive-routing traffic
- **2026-10-19** — Required explicit enable when creating WRED colors
- **2026-10-18** — Surfaced WRED profile commands in CLI help
- **2026-10-17** — Allowed creating a full WRED profile in one CLI shot
- **2026-10-15** — Fixed PDU dialect / outlet wiring for a spine power-off lab test

## 2026-09

- **2026-09-28** — Routed CoPP group/trap config through the validated write engine
- **2026-09-26** — Rejected queue WRED binds to missing or incomplete profiles
- **2026-09-26** — Fixed queue user-watermark reads to use the correct source
- **2026-09-22** — Added commas and rates to queue counter show output

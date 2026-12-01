# Merged pull requests (by repository)

Same set as [JOURNAL.md](./JOURNAL.md), grouped by repo. Titles only —
no private links here.

Author: pstanley-upscale · Total: **58** merged PRs

Colleagues: clickable Upscale PR URLs in [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).

## upscale-ai-network/ucli (40)

- 2026-12-01 — #3336 route override target writes through Translib
- 2026-11-30 — #3334 qos clear/load messages use industry port aliases
- 2026-11-30 — #3335 clear queue watermark (all ports) actually clears
- 2026-11-30 — #3332 Include max cable length in help string
- 2026-11-27 — #3287 persist template pfc disable as YANG-modeled empty pfc_enable
- 2026-11-25 — #3289 stop inventing cir=pir on pir-only writes
- 2026-11-25 — #3132 show hardware sdk buffer pools|statistics: require port <iface>
- 2026-11-24 — #3110 Add show asic buffer digest
- 2026-11-24 — #3030 Clear hardware counter interval via YANG default SET
- 2026-11-24 — #3134 restore platform default hash seed on no ecmp hash seed
- 2026-11-19 — #3131 hide PG byte columns the ASIC does not export
- 2026-11-18 — #3111 Include live QoS map tables in show roce status Managed Tables
- 2026-11-17 — #3085 Lower cable-length max from 10000m to 1000m
- 2026-11-16 — #3013 Restore platform/interface cable-length CLI round-trip
- 2026-11-12 — #3007 Show switchport commands in interface help
- 2026-11-12 — #2874 fix qos shape/police partial writes and CLI exit status
- 2026-11-11 — #2998 scope if-range qos load/clear to member ports
- 2026-11-11 — #2873 Reject out-of-range platform scheduler weights
- 2026-11-10 — #2646 Clarify show roce status when Applied Mode is not populated
- 2026-11-10 — #2670 Change default dataplane MTU from 9100 to 9216
- 2026-11-09 — #2872 show scheduler and buffer profile from queue/PG config
- 2026-11-09 — #2618 Scope show roce status MTU warnings to managed ports
- 2026-11-05 — #2732 check DEVICE_METADATA ecmp_type mirror writes on NBI branch
- 2026-10-30 — #2671 require spaced Ethernet <id> on buffer show filters
- 2026-10-30 — #2705 return JSON error when CONFIG_DB is unreachable
- 2026-10-30 — #2599 add CLI for buffer port-*-profile-list
- 2026-10-24 — #2600 Add load-balance adaptive enable/disable force
- 2026-10-23 — #2384 label the ETS share column Weight
- 2026-10-23 — #2347 add clear priority-group counters
- 2026-10-23 — #2531 include per-queue table in all-interfaces JSON
- 2026-10-23 — #2530 in-place WRED profile color field edits
- 2026-10-23 — #2532 Close route-map running-config stanzas with exit for paste-back
- 2026-10-20 — #2279 add WRED color enable toggle on existing profiles
- 2026-10-19 — #2278 require explicit enable on WRED color create
- 2026-10-18 — #2500 Show the WRED profile commands in help
- 2026-10-17 — #2476 Write a WRED profile in one shot
- 2026-09-28 — #2198 [NBI][W3] CoPP group/trap via Translib write engine (UPSW-9092)
- 2026-09-26 — #2182 Reject queue WRED binds to missing or incomplete profiles
- 2026-09-26 — #2194 read queue user watermarks from USER_WATERMARKS
- 2026-09-22 — #2147 feat(ucli): queue counters commas and rates

## upscale-ai-network/SkyOS (6)

- 2026-11-26 — #3312 docker-syncd-mlnx: per-port SDK buffer dump scripts
- 2026-11-24 — #3342 Install the show asic buffer digest host helper
- 2026-11-24 — #3243 syncd: defer ARN, stop ars-arn-daemon ERR syslogs
- 2026-11-19 — #3229 yang(flex_counter): POLL_INTERVAL defaults matching orchagent
- 2026-11-19 — #2857 Change default port MTU from 9100 to 9216
- 2026-11-13 — #3127 yang(qos): align TC/queue ranges with uCLI (0..7)

## upscale-ai-network/usystest (5)

- 2026-12-01 — #1406 tests/qos: ECN Phase 2 assert no drops via WredDrp
- 2026-11-18 — #1255 Skip ARN tests while ARN is deferred
- 2026-10-26 — #820 TB15 dual-faceplate ARS pin+spray hash collision (UPSW-13153)
- 2026-10-20 — #868 Remove day0 PIN_OFF ACL that sprays AR=0 RoCEv2
- 2026-10-15 — #782 Synaccess PDU dialect and TB15 Spine1 outlet for T2-spine-poweroff

## upscale-ai-network/sonic-mgmt-common (3)

- 2026-11-12 — #334 YANG RPC clear-queue-watermark (Spectrum uni/multi)
- 2026-11-04 — #303 reject incomplete WRED_PROFILE binds on QUEUE.wred_profile
- 2026-11-04 — #304 require explicit wred_<color>_enable with color thresholds

## upscale-ai-network/sonic-swss (2)

- 2026-11-17 — #304 Change default dataplane MTU from 9100 to 9216
- 2026-11-06 — #318 compute live queue transmit rates like interface rates

## upscale-ai-network/caspian-sonic-mgmt (1)

- 2026-10-24 — #519 Skip IP-IP DSCP mapping when IPINIP decap is unavailable

## upscale-ai-network/mellanox-load-balancing (1)

- 2026-10-20 — #9 Discover egress data pools in verify_egress_buffer SDK probe


# Merged pull requests

Author: [`pstanley-upscale`](https://github.com/pstanley-upscale)
Total: **58** merged PRs

## upscale-ai-network/ucli (40)

- 2026-12-01 — [#3336](https://github.com/upscale-ai-network/ucli/pull/3336) [UPSW-16225] fix(roce): route override target writes through Translib
- 2026-11-30 — [#3334](https://github.com/upscale-ai-network/ucli/pull/3334) [UPSW-16284] qos clear/load messages use industry port aliases
- 2026-11-30 — [#3335](https://github.com/upscale-ai-network/ucli/pull/3335) [UPSW-16276] clear queue watermark (all ports) actually clears
- 2026-11-30 — [#3332](https://github.com/upscale-ai-network/ucli/pull/3332) [UPSW-16394] Include max cable length in help string
- 2026-11-27 — [#3287](https://github.com/upscale-ai-network/ucli/pull/3287) [UPSW-15681] fix(roce): persist template pfc disable as YANG-modeled empty pfc_enable
- 2026-11-25 — [#3289](https://github.com/upscale-ai-network/ucli/pull/3289) [UPSW-16208] fix(scheduler): stop inventing cir=pir on pir-only writes
- 2026-11-25 — [#3132](https://github.com/upscale-ai-network/ucli/pull/3132) [UPSW-14231] show hardware sdk buffer pools|statistics: require port <iface>
- 2026-11-24 — [#3110](https://github.com/upscale-ai-network/ucli/pull/3110) [UPSW-15293] Add show asic buffer digest
- 2026-11-24 — [#3030](https://github.com/upscale-ai-network/ucli/pull/3030) [UPSW-14160][UPSW-15415] Clear hardware counter interval via YANG default SET
- 2026-11-24 — [#3134](https://github.com/upscale-ai-network/ucli/pull/3134) [UPSW-15607] fix(ecmp): restore platform default hash seed on no ecmp hash seed
- 2026-11-19 — [#3131](https://github.com/upscale-ai-network/ucli/pull/3131) [UPSW-14679] fix(qos): hide PG byte columns the ASIC does not export
- 2026-11-18 — [#3111](https://github.com/upscale-ai-network/ucli/pull/3111) [UPSW-15679] Include live QoS map tables in show roce status Managed Tables
- 2026-11-17 — [#3085](https://github.com/upscale-ai-network/ucli/pull/3085) [UPSW-15619] Lower cable-length max from 10000m to 1000m
- 2026-11-16 — [#3013](https://github.com/upscale-ai-network/ucli/pull/3013) [UPSW-14886] Restore platform/interface cable-length CLI round-trip
- 2026-11-12 — [#3007](https://github.com/upscale-ai-network/ucli/pull/3007) [UPSW-14772] Show switchport commands in interface help
- 2026-11-12 — [#2874](https://github.com/upscale-ai-network/ucli/pull/2874) UPSW-13853: fix qos shape/police partial writes and CLI exit status
- 2026-11-11 — [#2998](https://github.com/upscale-ai-network/ucli/pull/2998) [UPSW-14658] fix(qos): scope if-range qos load/clear to member ports
- 2026-11-11 — [#2873](https://github.com/upscale-ai-network/ucli/pull/2873) [UPSW-13523] Reject out-of-range platform scheduler weights
- 2026-11-10 — [#2646](https://github.com/upscale-ai-network/ucli/pull/2646) [UPSW-13336] Clarify show roce status when Applied Mode is not populated
- 2026-11-10 — [#2670](https://github.com/upscale-ai-network/ucli/pull/2670) [UPSW-13368] Change default dataplane MTU from 9100 to 9216
- 2026-11-09 — [#2872](https://github.com/upscale-ai-network/ucli/pull/2872) [UPSW-14199] fix(roce): show scheduler and buffer profile from queue/PG config
- 2026-11-09 — [#2618](https://github.com/upscale-ai-network/ucli/pull/2618) [UPSW-13339] Scope show roce status MTU warnings to managed ports
- 2026-11-05 — [#2732](https://github.com/upscale-ai-network/ucli/pull/2732) [UPSW-13781] fix: check DEVICE_METADATA ecmp_type mirror writes on NBI branch
- 2026-10-30 — [#2671](https://github.com/upscale-ai-network/ucli/pull/2671) UPSW-4800: require spaced Ethernet <id> on buffer show filters
- 2026-10-30 — [#2705](https://github.com/upscale-ai-network/ucli/pull/2705) [UPSW-13111] fix(ecmp): return JSON error when CONFIG_DB is unreachable
- 2026-10-30 — [#2599](https://github.com/upscale-ai-network/ucli/pull/2599) [UPSW-13020] add CLI for buffer port-*-profile-list
- 2026-10-24 — [#2600](https://github.com/upscale-ai-network/ucli/pull/2600) [UPSW-13305] Add load-balance adaptive enable/disable force
- 2026-10-23 — [#2384](https://github.com/upscale-ai-network/ucli/pull/2384) [UPSW-12191] fix(qos): label the ETS share column Weight
- 2026-10-23 — [#2347](https://github.com/upscale-ai-network/ucli/pull/2347) [UPSW-11984] add clear priority-group counters
- 2026-10-23 — [#2531](https://github.com/upscale-ai-network/ucli/pull/2531) [UPSW-11976] fix(qos): include per-queue table in all-interfaces JSON
- 2026-10-23 — [#2530](https://github.com/upscale-ai-network/ucli/pull/2530) feat(qos): in-place WRED profile color field edits
- 2026-10-23 — [#2532](https://github.com/upscale-ai-network/ucli/pull/2532) [UPSW-13028] Close route-map running-config stanzas with exit for paste-back
- 2026-10-20 — [#2279](https://github.com/upscale-ai-network/ucli/pull/2279) [UPSW-11440] feat(qos): add WRED color enable toggle on existing profiles
- 2026-10-19 — [#2278](https://github.com/upscale-ai-network/ucli/pull/2278) [UPSW-11337] fix(qos): require explicit enable on WRED color create
- 2026-10-18 — [#2500](https://github.com/upscale-ai-network/ucli/pull/2500) [UPSW-11685] Show the WRED profile commands in help
- 2026-10-17 — [#2476](https://github.com/upscale-ai-network/ucli/pull/2476) [UPSW-11685] Write a WRED profile in one shot
- 2026-09-28 — [#2198](https://github.com/upscale-ai-network/ucli/pull/2198) [NBI][W3] CoPP group/trap via Translib write engine (UPSW-9092)
- 2026-09-26 — [#2182](https://github.com/upscale-ai-network/ucli/pull/2182) [UPSW-11269] Reject queue WRED binds to missing or incomplete profiles
- 2026-09-26 — [#2194](https://github.com/upscale-ai-network/ucli/pull/2194) [UPSW-11300] fix(qos): read queue user watermarks from USER_WATERMARKS
- 2026-09-22 — [#2147](https://github.com/upscale-ai-network/ucli/pull/2147) [UPSW-11149][UPSW-11214] feat(ucli): queue counters commas and rates

## upscale-ai-network/SkyOS (6)

- 2026-11-26 — [#3312](https://github.com/upscale-ai-network/SkyOS/pull/3312) [UPSW-14231] docker-syncd-mlnx: per-port SDK buffer dump scripts
- 2026-11-24 — [#3342](https://github.com/upscale-ai-network/SkyOS/pull/3342) [UPSW-15293] Install the show asic buffer digest host helper
- 2026-11-24 — [#3243](https://github.com/upscale-ai-network/SkyOS/pull/3243) [UPSW-15492] syncd: defer ARN, stop ars-arn-daemon ERR syslogs
- 2026-11-19 — [#3229](https://github.com/upscale-ai-network/SkyOS/pull/3229) [UPSW-14160][UPSW-15415] yang(flex_counter): POLL_INTERVAL defaults matching orchagent
- 2026-11-19 — [#2857](https://github.com/upscale-ai-network/SkyOS/pull/2857) [UPSW-13368] Change default port MTU from 9100 to 9216
- 2026-11-13 — [#3127](https://github.com/upscale-ai-network/SkyOS/pull/3127) [UPSW-14823] yang(qos): align TC/queue ranges with uCLI (0..7)

## upscale-ai-network/usystest (5)

- 2026-12-01 — [#1406](https://github.com/upscale-ai-network/usystest/pull/1406) [UPSW-16392] tests/qos: ECN Phase 2 assert no drops via WredDrp
- 2026-11-18 — [#1255](https://github.com/upscale-ai-network/usystest/pull/1255) [UPSW-15492] Skip ARN tests while ARN is deferred
- 2026-10-26 — [#820](https://github.com/upscale-ai-network/usystest/pull/820) test(t1-26): TB15 dual-faceplate ARS pin+spray hash collision (UPSW-13153)
- 2026-10-20 — [#868](https://github.com/upscale-ai-network/usystest/pull/868) Remove day0 PIN_OFF ACL that sprays AR=0 RoCEv2
- 2026-10-15 — [#782](https://github.com/upscale-ai-network/usystest/pull/782) fix(qos): Synaccess PDU dialect and TB15 Spine1 outlet for T2-spine-poweroff

## upscale-ai-network/sonic-mgmt-common (3)

- 2026-11-12 — [#334](https://github.com/upscale-ai-network/sonic-mgmt-common/pull/334) [UPSW-13449] fix(qos): YANG RPC clear-queue-watermark (Spectrum uni/multi)
- 2026-11-04 — [#303](https://github.com/upscale-ai-network/sonic-mgmt-common/pull/303) [UPSW-13382] fix(cvl): reject incomplete WRED_PROFILE binds on QUEUE.wred_profile
- 2026-11-04 — [#304](https://github.com/upscale-ai-network/sonic-mgmt-common/pull/304) [UPSW-13378] fix(cvl): require explicit wred_<color>_enable with color thresholds

## upscale-ai-network/sonic-swss (2)

- 2026-11-17 — [#304](https://github.com/upscale-ai-network/sonic-swss/pull/304) [UPSW-13368] Change default dataplane MTU from 9100 to 9216
- 2026-11-06 — [#318](https://github.com/upscale-ai-network/sonic-swss/pull/318) [UPSW-13337] feat(qos): compute live queue transmit rates like interface rates

## upscale-ai-network/caspian-sonic-mgmt (1)

- 2026-10-24 — [#519](https://github.com/upscale-ai-network/caspian-sonic-mgmt/pull/519) UPSW-13231: Skip IP-IP DSCP mapping when IPINIP decap is unavailable

## upscale-ai-network/mellanox-load-balancing (1)

- 2026-10-20 — [#9](https://github.com/upscale-ai-network/mellanox-load-balancing/pull/9) UPSW-11824: Discover egress data pools in verify_egress_buffer SDK probe


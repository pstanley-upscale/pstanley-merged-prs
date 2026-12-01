# Contribution journal

Chronological log of **merged** pull requests I authored.
Entries stand alone for readers without Upscale GitHub access.

Colleagues with Upscale access: full PR URLs are in [PRIVATE_LINKS.md](./PRIVATE_LINKS.md).

Format: `YYYY-MM-DD` · `repo` · what shipped

## 2026-12 (2 merges)

- **2026-12-01** · `ucli` · route override target writes through Translib
- **2026-12-01** · `usystest` · tests/qos: ECN Phase 2 assert no drops via WredDrp

## 2026-11 (34 merges)

- **2026-11-30** · `ucli` · qos clear/load messages use industry port aliases
- **2026-11-30** · `ucli` · clear queue watermark (all ports) actually clears
- **2026-11-30** · `ucli` · Include max cable length in help string
- **2026-11-27** · `ucli` · persist template pfc disable as YANG-modeled empty pfc_enable
- **2026-11-26** · `SkyOS` · docker-syncd-mlnx: per-port SDK buffer dump scripts
- **2026-11-25** · `ucli` · stop inventing cir=pir on pir-only writes
- **2026-11-25** · `ucli` · show hardware sdk buffer pools|statistics: require port <iface>
- **2026-11-24** · `SkyOS` · Install the show asic buffer digest host helper
- **2026-11-24** · `ucli` · Add show asic buffer digest
- **2026-11-24** · `SkyOS` · syncd: defer ARN, stop ars-arn-daemon ERR syslogs
- **2026-11-24** · `ucli` · Clear hardware counter interval via YANG default SET
- **2026-11-24** · `ucli` · restore platform default hash seed on no ecmp hash seed
- **2026-11-19** · `ucli` · hide PG byte columns the ASIC does not export
- **2026-11-19** · `SkyOS` · yang(flex_counter): POLL_INTERVAL defaults matching orchagent
- **2026-11-19** · `SkyOS` · Change default port MTU from 9100 to 9216
- **2026-11-18** · `usystest` · Skip ARN tests while ARN is deferred
- **2026-11-18** · `ucli` · Include live QoS map tables in show roce status Managed Tables
- **2026-11-17** · `sonic-swss` · Change default dataplane MTU from 9100 to 9216
- **2026-11-17** · `ucli` · Lower cable-length max from 10000m to 1000m
- **2026-11-16** · `ucli` · Restore platform/interface cable-length CLI round-trip
- **2026-11-13** · `SkyOS` · yang(qos): align TC/queue ranges with uCLI (0..7)
- **2026-11-12** · `ucli` · Show switchport commands in interface help
- **2026-11-12** · `ucli` · fix qos shape/police partial writes and CLI exit status
- **2026-11-12** · `sonic-mgmt-common` · YANG RPC clear-queue-watermark (Spectrum uni/multi)
- **2026-11-11** · `ucli` · scope if-range qos load/clear to member ports
- **2026-11-11** · `ucli` · Reject out-of-range platform scheduler weights
- **2026-11-10** · `ucli` · Clarify show roce status when Applied Mode is not populated
- **2026-11-10** · `ucli` · Change default dataplane MTU from 9100 to 9216
- **2026-11-09** · `ucli` · show scheduler and buffer profile from queue/PG config
- **2026-11-09** · `ucli` · Scope show roce status MTU warnings to managed ports
- **2026-11-06** · `sonic-swss` · compute live queue transmit rates like interface rates
- **2026-11-05** · `ucli` · check DEVICE_METADATA ecmp_type mirror writes on NBI branch
- **2026-11-04** · `sonic-mgmt-common` · reject incomplete WRED_PROFILE binds on QUEUE.wred_profile
- **2026-11-04** · `sonic-mgmt-common` · require explicit wred_<color>_enable with color thresholds

## 2026-10 (18 merges)

- **2026-10-30** · `ucli` · require spaced Ethernet <id> on buffer show filters
- **2026-10-30** · `ucli` · return JSON error when CONFIG_DB is unreachable
- **2026-10-30** · `ucli` · add CLI for buffer port-*-profile-list
- **2026-10-26** · `usystest` · TB15 dual-faceplate ARS pin+spray hash collision (UPSW-13153)
- **2026-10-24** · `ucli` · Add load-balance adaptive enable/disable force
- **2026-10-24** · `caspian-sonic-mgmt` · Skip IP-IP DSCP mapping when IPINIP decap is unavailable
- **2026-10-23** · `ucli` · label the ETS share column Weight
- **2026-10-23** · `ucli` · add clear priority-group counters
- **2026-10-23** · `ucli` · include per-queue table in all-interfaces JSON
- **2026-10-23** · `ucli` · in-place WRED profile color field edits
- **2026-10-23** · `ucli` · Close route-map running-config stanzas with exit for paste-back
- **2026-10-20** · `mellanox-load-balancing` · Discover egress data pools in verify_egress_buffer SDK probe
- **2026-10-20** · `ucli` · add WRED color enable toggle on existing profiles
- **2026-10-20** · `usystest` · Remove day0 PIN_OFF ACL that sprays AR=0 RoCEv2
- **2026-10-19** · `ucli` · require explicit enable on WRED color create
- **2026-10-18** · `ucli` · Show the WRED profile commands in help
- **2026-10-17** · `ucli` · Write a WRED profile in one shot
- **2026-10-15** · `usystest` · Synaccess PDU dialect and TB15 Spine1 outlet for T2-spine-poweroff

## 2026-09 (4 merges)

- **2026-09-28** · `ucli` · [NBI][W3] CoPP group/trap via Translib write engine (UPSW-9092)
- **2026-09-26** · `ucli` · Reject queue WRED binds to missing or incomplete profiles
- **2026-09-26** · `ucli` · read queue user watermarks from USER_WATERMARKS
- **2026-09-22** · `ucli` · feat(ucli): queue counters commas and rates


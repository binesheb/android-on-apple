# Test and recovery plan

Status: planned, no physical tests executed. Release qualification requires exact device/host/tool revisions, artifact digest, sanitized evidence, reviewer/date and pass/fail. A mocked test is not a hardware test. Maintainer approves any device operation.

## Lab readiness and stop conditions

Use a spare, authorized device with confirmed ownership, exact SKU, known battery/charging health, direct cable, stable host, backup verified by owner, adequate free storage and an independently reviewed recovery procedure. Keep personal accounts, SIM, sensitive files and shared network out of the lab; physical access controlled. Obtain hardware-specific monitored temperature/charging limits and a safe shutdown path before any boot attempt; stop on missing telemetry, abnormal temperatures, swelling, power instability, USB disconnect, wrong target, unexpected write, low space or error. Do not repeat unreviewed failed writes. Never claim backup guarantees recovery. Document relevant Apple/vendor recovery documentation for exact model; recovery that erases data requires separate explicit approval. No commands here authorize device modifications.

## Test catalogue

| ID | Type | Test / expected observable result |
|---|---|---|
| T01 | Host/mock + physical read-only | Exact identification; reject unknown model, missing fields, insufficient space, inconsistent target, unsafe host; no writes during preflight. |
| T02 | Host build | Verify pinned sources, all digests and licenses; clean build, compare independent artifacts or explain non-determinism; reject tampered inputs. |
| T03 | Physical | Five cold tethered boots to Android UI; record kernel/userspace logs, time and exact image. |
| T04 | Physical / approved | Confirm backup and owner-reviewed recovery; three Android/iOS return cycles and removal/rollback drill; compare synthetic iOS data before/after, no unintended modifications. |
| T05 | Physical | Touch grid, orientation, display rendering, UI 30-minute interaction and basic accessibility checks. |
| T06 | Host/mock + physical | Android synthetic data persists 3 restarts; low-space and interruption handling; no unexpected writable iOS data exposure. |
| T07 | Host + physical | Authorized USB diagnostics, verify debug listener inventory on isolated network; reject unauthenticated connection, no default credentials. |
| T08 | Physical | Connect to isolated lab access point, DHCP/DNS/HTTPS and reboot reconnect, no credentials in logs. |
| T09 | Host + physical | Offline open-source test APK and native-library ABI/page-size test; report unsupported apps honestly. |
| T10 | Physical safety | Verify approved limits, telemetry, charging and stop mechanism before extended testing; monitor and record temperature/battery without bypassing thermal safety. |
| T11 | Host + physical | Inspect kernel config/device tree/init/HAL/VINTF evidence; test advertised functional interfaces; record incompatibilities. |
| T12 | Physical | Monitored charge/discharge, suspend/resume, reboot, soak (24h only after proven safe), no uncontrolled heat. |
| T13 | Physical | Distinguish software vs hardware rendering with renderer/benchmark evidence; observe stability and thermal regression. |
| T14 | Physical | Playback, recording, routing, permissions, Bluetooth pairing and transfer separately; no claim unless test passes. |
| T15 | Physical | Camera and sensor features individually; permissions, motion/reorientation, stable capture and privacy. |
| T16 | Host + physical | Verify signatures/checksums, compatible allowlist, wrong/tampered artifact rejection, fresh install, upgrade and rollback (only after owner-approved release gates). |
| T17 | Research then physical | Modem legal/security feasibility; carrier-independent safety plan, no emergency service call tests without proper authorized facility; no claim until verified. |
| T18 | Research then physical | Additional SKU or untethered feasibility and rollback; exact device authorization, no automatic expansion. |
| T19 | Host/mock then physical | Safe installer UX: no writes by default; explicit confirmation, invalid inputs/rejection, dry-run, cancellation, bounded timeouts, clear errors. |
| T20 | Host + physical | Synthetic log redaction (tokens, PSKs, unique device IDs and personal content); diagnostic opt-in export and retention. |
| T21 | Security | Threat/rights inventory, lockfiles/SBOM, secrets and dependency scan, CI least privilege, debug isolation/SELinux evidence and release blocker triage. |
| T22 | Host / docs | Run python3 scripts/check_docs.py; check relative doc links, stable PRD/roadmap IDs, test IDs, roadmap coverage and required files; fetch remote commit and compare actual contents. |

## Evidence template (use sanitized records in appropriate docs)

Date/time zone, reviewer, commit, test ID, requirement/milestone, exact model identifier/iOS version, host and tool version, anonymized lab label (never serial/IMEI/UDID), artifact digest, command or observation, expected vs actual, PASS/FAIL/BLOCKED, failure cause, mitigations, residual risk and related finding ID. Keep raw logs local to authorized lab, review before sharing.

## Failure handling and release rollback

Stop, disconnect only if safe according to device-specific guidance, capture sanitized stage/logs; do not retry automatically or issue destructive commands. Assess host vs boot vs kernel vs storage failure. Preserve backup and evidence; notify owner. Use only reviewed model-specific recovery procedure to return to iOS. If reinstallation or erasure is needed, get separate informed owner approval. After success verify synthetic files, basic iOS boot and battery health, then update compatibility and findings. If recovery cannot be demonstrated, release remains blocked.

## Modern-device tests

| ID | Type | Test / expected observable result |
|---|---|---|
| T23 | Research/read-only | Exact model/iOS, dated evidence, no writes; unknown capabilities explicit. |
| T24 | Physical | Local emulator boot/APK and thermal/performance tests; separately verify documented virtualization availability. |
| T25 | Host + physical | Authenticated TLS browser access to isolated Android host, interactive UI, APK and session cleanup; reject unauthorized access. |
| T26 | Host + physical | Label native, emulated, virtual and remote modes; disable unsupported modes; record exact device and host. |

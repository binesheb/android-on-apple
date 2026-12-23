# Device and subsystem compatibility

Last reviewed: 2026-12-23. **No AoA-qualified device exists.** Upstream-reported results are not equivalent to an AoA test.

Legend: UPSTREAM = documented externally only; UNKNOWN = not assessed; CANDIDATE = research target; BLOCKED = prerequisites absent; VERIFIED = AoA artifacts tested on exact SKU with evidence.

| Device / identifier | External evidence | AoA scope / status |
|---|---|---|
| iPhone 7 / iPhone9,3 | iDroidik reports Android 16 on one device (iOS 15.8.8); Sandcastle beta family | First CANDIDATE; BLOCKED pending physical device, pinned source and reviewed recovery |
| iPhone 7 / iPhone9,1 | iDroidik setup lists as candidate; no equivalent direct test confirmed | CANDIDATE after 9,3; UNKNOWN |
| iPhone 7 Plus | Sandcastle beta family; do not infer same support from iPhone 7 | Future CANDIDATE; UNKNOWN |
| iPod touch 7 | Sandcastle beta list | Future research; UNKNOWN |
| iPhone 8/8 Plus/X | Not supported by Sandcastle's published beta list | Future feasibility only; UNKNOWN |
| Newer iPhones, iPad, Apple TV, Mac | No evidence evaluated here | Out of initial scope; UNKNOWN |

Exact SKU, board, iOS build, host toolchain, firmware availability and artifact hash must accompany every AoA hardware result. Never use a family name as a device allowlist.

## First-target capability matrix (reference iPhone9,3)

| Capability | iDroidik external report | AoA status / test |
|---|---|---|
| Native Android UI | Reported | UNKNOWN T03 |
| Tethered boot | Required | UNKNOWN T03 |
| Touch/display | Reported | UNKNOWN T05 |
| Wi-Fi/internet | Reported | UNKNOWN T08 |
| USB ADB | Reported | UNKNOWN T07 |
| Persistent Android data | Reported with setup | UNKNOWN T06 |
| APK installation | Limited / page-size constraints | UNKNOWN T09 |
| Return to iOS / recovery | Described upstream; not AoA-tested | UNKNOWN T04 |
| GPU acceleration | Not working in reference | UNKNOWN T13 |
| Camera | Not working in reference | UNKNOWN T15 |
| Cellular/calls/SMS | Not working in reference | UNKNOWN T17 |
| Bluetooth | Not working in reference | UNKNOWN T14 |
| Audio | Not working in reference | UNKNOWN T14 |
| Standalone/untethered boot | Not working in reference | UNKNOWN T18 |
| Power/thermal/charging | Incomplete evidence; high-risk | UNKNOWN T10/T12 |
| Sensors/suspend/biometrics/NFC | No AoA evidence | UNKNOWN T12/T15 |
| SELinux enforcing / secure debug | Reference is a development build, with material weaknesses | UNKNOWN T21 |

Evidence references: [Sandcastle status](https://projectsandcastle.org/status), [iDroidik state](https://github.com/Aisamo-fi/iDroidik/blob/main/docs/STATE.md). When testing, record anonymized lab device label, exact model/build, AoA commit, artifact digest, host, test ID, objective observation, pass/fail and reviewer/date. Do not include serial/UDID/IMEI/keys.

## Modern iPhone assessment

Every current and future generation is a research target. Record exact model, iOS build, date and evidence separately for native boot, tethered boot, local emulation, hardware virtualization and remote browser access. All modern-device AoA modes are UNKNOWN until tested. Remote execution is not native compatibility. Reassess each generation and major iOS release (T23–T26).

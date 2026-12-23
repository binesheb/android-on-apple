# Product requirements document — Android on Apple (AoA)

Version: 0.1 | Baseline: 2026-12-23 | Status: proposed engineering requirements; no implementation claims
Product owner / repository maintainer: binesheb. Technical ownership of individual tasks remains unassigned unless confirmed.

## 1. Product vision and problem

Useful Apple hardware can outlive its supported software or a user's preferred OS. AoA aims to enable community-maintained, native Android on compatible Apple devices with explicit evidence, transparent safety boundaries, reproducible builds and a practical recovery path. It is an independent engineering project, not a rebrand of prior work. Reuse compatible kernel, boot support, device configuration, HAL and Android tooling rather than reinventing components without justification.

Success means a verified port that boots Android directly on physical hardware, initially with computer assistance, leaves the existing iOS installation recoverable, and has clearly documented limitations. Daily-driver usability is a future goal, not a promise.

## 2. Personas and use cases

- Hardware developer: reproduce a known-good boot, capture sanitized logs, isolate driver regressions.
- Android platform engineer: build and debug device-specific kernel/vendor integration against pinned AOSP/GSI inputs.
- Owner of spare iPhone: check exact model, validate backup and reversibility, experiment with Android without relying on it for calls or authentication.
- Open-source contributor: locate a scoped issue, review license/provenance, submit a testable patch and upstream improvements.
- Future end user: install a sufficiently qualified release, use a documented subset of hardware, update or remove it safely. Not a launch persona.

## 3. Scope and phased product boundaries

P0 research / baseline: iPhone 7 iPhone9,3 reference only, ARM64/A10 family, exact iOS build and host pinned after feasibility. iPhone9,1 is a candidate only. Reference upstream reports Android 16; evaluate its pinned GSI and Linux 5.4 reference as a reproducibility experiment, not an endorsement of its current security. Compare an AOSP-built image and current supported kernel options; choose supported baseline via an ADR after evidence. A tethered boot is acceptable. Primary host macOS, Linux host evaluation later. AOSP without proprietary Google apps.

P1 experimental port: reproducible host-side assembly, read-only preflight, reversible owner-controlled installation, boot/log capture, display/touch, persistent isolated Android data, basic Wi-Fi, USB diagnostics, APK smoke tests, thermal safeguards and documented recovery. No public installer before the gates below.
P2 developer preview: stable power/storage, kernel/vendor maintenance, SELinux enforcement plan, restricted ADB, input, graphics and audio research; expand model verification only per exact SKU.
P3 usable alpha/beta: independent release packaging and update/rollback, application compatibility, security maintenance, battery/power, suspend/resume, GPU, audio, Bluetooth and camera where achievable.
P4 long-term research: cellular/telephony, sensors, biometrics, NFC, untethered boot and additional Apple devices only if legally and technically feasible. Cellular/emergency calling must not be relied on absent validation. No delivery guarantee.

Out of scope: bypassing ownership or account controls, obtaining another user's data, modifying iOS user-data partitions without explicit approval, bundling proprietary Apple/Google firmware/apps, claiming universal model compatibility, certification or warranty support, or offering a production phone before safety/security verification.

## 4. Functional requirements

Priorities MoSCoW: M = must at indicated phase; S = should; C = candidate. Acceptance is provisional until the target is selected and recorded in the roadmap. See TEST-PLAN.md for test IDs.

| ID | Phase / priority | Requirement | Measurable acceptance |
|---|---|---|---|
| AOA-FR-001 | P0 M | Exact device identification and preflight | Read-only report captures model identifier, board/SoC, iOS build, host OS/tool versions, storage, cable/USB state where observable; unknown model or insufficient space is rejected before a write (T01). |
| AOA-FR-002 | P0 M | Upstream baseline reproducibility | Pin all input commits/tags plus digests, commands, license records; recreate binary or document reproducible exceptions (T02). |
| AOA-FR-003 | P1 M | Native tethered boot | Boot on authorized spare target with Android UI and sanitized kernel/userspace logs; 5 consecutive cold boot attempts succeed (T03). |
| AOA-FR-004 | P1 M | Non-destructive coexistence and recovery | Backup verified before write; 3 Android-to-iOS return cycles; no unexpected changes to iOS user data; uninstall/rollback reviewed and executed on test device (T04). |
| AOA-FR-005 | P1 M | Display and touch | Android UI renders; responsive touch across grid, orientation and 30-minute interaction; no framebuffer crash (T05). |
| AOA-FR-006 | P1 M | Isolated Android storage | Test data remains after 3 restarts; iOS user data not mounted writable by AoA; low-space and interrupted write fail safely (T06). |
| AOA-FR-007 | P1 S | USB debugging | Authorized USB diagnostic connection and sanitized logs; no unauthenticated network debug listener (T07). |
| AOA-FR-008 | P1 S | Wi-Fi | Associate to isolated test AP, DHCP/DNS/HTTPS, reconnect after reboot; no default credentials retained in artifacts (T08). |
| AOA-FR-009 | P1 S | Basic Android app support | Offline open-source test APK (Java) installs/launches/uninstalls; arm64 native library page-size compatibility explicitly tested (T09). |
| AOA-FR-010 | P1 M | Fail-safe thermal and battery controls | Observe temperature/charging/battery behavior in monitored lab; approved hardware limits and automatic/manual stop thresholds documented; abort when readings unavailable or unsafe (T10). |
| AOA-FR-011 | P2 M | Device configuration/HAL inventory | Document actual kernel config, device trees, init, drivers and HAL manifests; no false advertised capability; VINTF check results recorded (T11). |
| AOA-FR-012 | P2 S | Power management | Verify battery reporting, charging, suspend/resume cycles, no uncontrolled heating; record tests (T10/T12). |
| AOA-FR-013 | P2 S | Hardware graphics acceleration | Rendering test with verified acceleration rather than software renderer, crash/thermal regression tests (T13). |
| AOA-FR-014 | P2 S | Audio and Bluetooth | Playback/capture and pairing/transfer validated separately; audio routing and permissions pass (T14). |
| AOA-FR-015 | P3 C | Camera/sensors | Per-device camera, accelerometer and other claimed sensor functions independently tested (T15). |
| AOA-FR-016 | P3 M | Secure release/update/rollback | Versioned signed artifacts with checksums, compatible device allowlist, verified clean install, update and rollback; reject wrong/tampered image (T16). |
| AOA-FR-017 | P4 C | Telephony/cellular research | Document legal, modem/driver and safety feasibility; no emergency-call claim; independently validate any eventual feature before advertising (T17). |
| AOA-FR-018 | P4 C | Untethered boot / broader device coverage | Feasibility and reversible recovery per SKU; no unsupported-device writes; no guarantee (T18). |
| AOA-FR-019 | P1 M | Installer UX | Read-only default, clear target/space/power/backup summary, explicit typed write confirmation, cancellation, bounded timeouts and meaningful errors; mock failure tests before device test (T19). |
| AOA-FR-020 | P2 M | Health and crash diagnostics | Capture sanitized build/device capabilities and error stage without keys, unique device IDs or user content; offline opt-in export, documented retention (T20). |

## 5. Non-functional requirements

| ID | Requirement | Acceptance |
|---|---|---|
| AOA-NFR-001 | Safety and data integrity | No automatic destructive or unsupported device operation; recovery plan and owner-confirmed backup gate; abort on inconsistent target identity or error. T01/T04/T19. |
| AOA-NFR-002 | Provenance / build | Immutable inputs, artifact SHA-256, source/license manifest, clean build logs; two independent builds compared wherever feasible; deviations documented. T02/T16. |
| AOA-NFR-003 | Security | Threat model, least privilege, isolated debug, no default credentials, no personal account use on dev builds; enforced SELinux and current vulnerability review required before beta, not assumed. T07/T21. |
| AOA-NFR-004 | Privacy | No telemetry by default; explicit opt-in local diagnostics with redaction; no proprietary firmware/user data in repo or artifacts. T20/T21. |
| AOA-NFR-005 | Stability | Minimum 5/5 tethered boots, 30-minute UI session, 3 restart persistence cycles; later 24-hour lab soak and regression report for beta. T03/T05/T06/T12. |
| AOA-NFR-006 | Performance | Establish reproducible boot time, UI frame timing, idle RAM, thermal and battery baseline on exact device; set realistic target after baseline; no comparative claim without metrics. T03/T10/T13. |
| AOA-NFR-007 | Licensing | Review each component at exact revision; retain license notices, source obligations and modifications; no unauthorized redistribution or trademark confusion. T02/T21. |
| AOA-NFR-008 | Maintainability | Canonical PRD/roadmap/compatibility, ADRs, tests, issue IDs and changelog updated as changes occur; no dependence on chat history. T22. |
| AOA-NFR-009 | Release quality | No public boot package until device and recovery evidence; no beta with unresolved critical/high release-blocking findings; signed/pinned artifacts and verifiable SBOM/source offer as applicable. T16/T21. |
| AOA-NFR-010 | Accessibility and localization | Installer CLI readable, actionable exit messages and confirmation without color-only cues; Android accessibility features evaluated where present. T19/T05. |

## 6. Intended user journey (after qualified preview)

1. Read version-specific compatibility and warnings; confirm user owns spare device.
2. Run read-only device preflight and check available recovery/backup resources.
3. Obtain approved release; verify signature, digest, exact target and license notes.
4. Review storage impact and recoverability; explicitly authorize installation. If gate fails, do not continue.
5. Tether boot using reviewed tools; view progress stage and diagnostics; abort safely on error.
6. Exercise only declared supported features; generate sanitized report voluntarily.
7. Return to iOS using reviewed recovery process; retain Android data only where supported; remove experimental data if desired after backup and owner approval.

## 7. Deliverables and exit gates

- Research v0.0.x: PRD, source inventory, legal review, ownership/backup checklist and approved test plan. Docs-only release may be labeled documentation, never a ROM.
- Internal baseline: pinned source and reproducible host build; no destructive deployment. Exact device + host available.
- Developer preview v0.1.x: all P1 M requirements pass on at least one precisely identified device; unsupported features explicit; signed checksummed build, recovery drill and release blockers cleared. No claim of consumer readiness.
- Alpha: expanded functionality with documented source, regression tests, limited device allowlist, update/rollback and threat model.
- Beta: enforcement, patch maintenance, independent recovery test, 24h soak, no unresolved release-blocking critical/high risks; model-specific evidence and accessibility checks.
- Stable: justified definition and compatibility/security/recovery standards approved by maintainer after beta evidence. Not scheduled.

## 8. Risks, dependencies and open decisions

Aging legacy kernel and exploit-dependent boot chain; APFS/storage corruption; battery/thermal damage; provenance/license gaps; unavailable drivers; vendor interface/page-size incompatibility; limited lab hardware; no guarantee of modem/GPU/biometrics; lack of secure boot equivalence. See canonical roadmap for actionable risk/finding records. User-owned iPhone 7 exact SKU/iOS build, Mac, cable, backup and lab safety plan not yet confirmed. Project-owned code license (proposed Apache-2.0 or MIT after review) and naming check await maintainer. Evaluate AOSP vs GSI, host support, source strategy, release signing and lab hardware after reference reproduction.

## 9. Requirements traceability and change control

Each requirement maps to a milestone in IMPLEMENTATION-ROADMAP.md and T-ID in TEST-PLAN.md. Status derives from recorded tests, never upstream claims. Change requests must identify affected IDs, rationale, priority, acceptance criteria, dependency and maintainer decision. Keep numbered IDs stable even if deferred. Document device/version scope with each result.

## 10. Modern iPhone testing (approved 2026-12-23)

Maintain parallel native boot research and non-destructive testing on current and future iPhones. Prioritize authenticated browser-based remote Android, then local emulation and documented virtualization feasibility. Remote execution is not native support. Assess exact model and iOS version at each generation and major iOS release. Never authorize writes on unknown devices.

| ID | Phase / priority | Requirement | Measurable acceptance |
|---|---|---|---|
| AOA-FR-021 | P0 M | Modern iPhone research | Record exact model/iOS and dated feasibility evidence (T23). |
| AOA-FR-022 | P0 M | Read-only capability detection | Unknown capabilities explicit; no writes (T23). |
| AOA-FR-023 | P1 S | Local emulation | Boot licensed image, test APK and measure thermal/performance on exact device (T24). |
| AOA-FR-024 | P1 C | Virtualization | Verify documented API/entitlement and actual acceleration (T24). |
| AOA-FR-025 | P1 M | Remote testing | Authenticated isolated browser session, Android UI and APK test, cleanup (T25). |
| AOA-FR-026 | P0 M | Generation review | Reassess every new iPhone and major iOS release (T23). |
| AOA-FR-027 | P2 S | Unified interface | Label execution mode and disable unsupported modes (T26). |

# Canonical implementation roadmap and verification tracker

Baseline: 2026-12-23 | Lifecycle: research, pre-alpha. Owner of repository: binesheb; no task assignees confirmed. No imported source, build or hardware evidence. This is the sole finding-to-implementation register. Preserve identifiers and link GitHub issues here; never create a parallel tracker.

Statuses: NOT ASSESSED, OPEN, PLANNED, IN PROGRESS, BLOCKED, FIXED—UNVERIFIED, VERIFIED, ACCEPTED RISK. VERIFIED means implemented and acceptance evidence recorded; ACCEPTED RISK requires explicit maintainer decision and review date. Priorities P0 safety/gate, P1 high-value baseline, P2 improvements, P3 research.

## Milestones

| ID | Phase | Scope / PRD trace | Dependency | Status | Gate / acceptance |
|---|---|---|---|---|---|
| M00 | Research | PRD, decisions, compatibility, provenance policy, recovery test plan; NFR-007/008 | F-011 | VERIFIED | T22 passed locally and all 13 files remotely matched baseline commit 0247bdb98b808b2ee24df3811d3c95cbddf44608 |
| M01 | Research | Exact source/revision inventory and license clearance; FR-002, NFR-002/007 | UP-001–009, F-003, F-009 | PLANNED | All candidate entries classified, lock manifest and review; reproducible host plan |
| M02 | Research | Read-only preflight + lab procedure; FR-001/019, NFR-001/010 | M01, F-001, F-002, F-004 | PLANNED | Mocked T01/T19 incl unsupported/cancel/low-space; real lab hardware confirmed before write |
| M03 | Internal baseline | Source build/assemble reproducible reference; FR-002, NFR-002/006 | M01, F-005, F-006, F-009 | PLANNED | T02 pinned input and artifact hashes; host build logs, no physical writes |
| M04 | Lab tethered boot | Authorized spare exact SKU, return to iOS, storage isolation; FR-003/004/006/010, NFR-001/005 | M02/M03, F-001, F-002, F-006, F-007 | BLOCKED | T03/04/06/10 pass; owner-approved recovery and thermal stop plan |
| M05 | Lab usability | Touch/display, USB diagnostics, Wi-Fi, app tests; FR-005/007/008/009, NFR-003/004/005/006/010 | M04, F-006, F-007, F-008 | BLOCKED | T05/07/08/09 evidence with explicit limitations; no network root listener |
| M06 | Preview qualification | Signed/versioned artifacts, testing, install/rollback; FR-016/019/020, NFR-001/002/003/004/007/009 | M04/M05, F-003, F-004, F-005, F-008, F-009 | BLOCKED | P1 M tests and preview release gate below; no unsupported claims |
| M07 | Driver/hardening | FR-011/012/013/014/020, NFR-003/005/006 | M04, F-005, F-006, F-007, F-008 | BLOCKED | T10/11/12/13/14/20/21, current-supported kernel feasibility, measured regression |
| M08 | Alpha/beta | FR-015/016 plus NFR-001–010 | M06/M07, F-005, F-007, F-008, F-009 | BLOCKED | T15/16/20/21/22, recovery drill, 24h soak; no high/critical gating issue |
| M09 | Expansion | FR-017/018, exact additional device feasibility | M08; F-001, F-007, F-010 | NOT ASSESSED | T17/T18 and model-specific release gates; no promise of completion |

All PRD shorthand FR/NFR references inherit the prefix AOA-. No calendar deadline; milestones are evidence-gated.

## Canonical findings and tasks

The entries below identify risk or missing evidence, not confirmed exploitable flaws in AoA. Each is assessed against baseline (documentation-only). No owner assigned unless explicitly known. Reviewer/date below refers to initial documentation assessment only; verification requires actual test evidence.

| ID / severity / confidence | Evidence and impact / assets | Solution / dependency / task | Status and testable acceptance | Verification evidence / reviewer-date / residual risk |
|---|---|---|---|---|
| AOA-F-001 / High / high | COMPATIBILITY first-target: hardware, iOS and host not confirmed; device safety and reproducibility | M02: obtain exact authorized spare SKU, version, Mac/cable, space, backup; record anonymized inventory | BLOCKED; T01 passes on exact hardware before writes | No device available; initial review 2026-12-23; misidentification and data loss remain |
| AOA-F-002 / Critical / high | PRD FR-004/006, architecture storage: no recovery test; iOS/data loss risk | M02/M04: reviewed storage plan, read-only defaults, backup validation and 3 recovery cycles | BLOCKED; T04/T06 with independently recorded successful return, data preservation and interruption handling | None; initial review 2026-12-23; physical failure remains possible |
| AOA-F-003 / High / high | UPSTREAM reuse policy: no exact lockfile/license approval; copyright and distribution risk | M01: review licenses per file/dependency, notices, source obligations, proprietary firmware exclusion; maintainer chooses original license | PLANNED; all shipped components approved with exact revision and applicable licenses/source; T02/T21 | No code imported; initial review 2026-12-23; rights uncertainty remains until review |
| AOA-F-004 / High / high | PRD FR-001/019: no host preflight, installer or device allowlist; accidental write risk | M02/M06: implement mock-tested read-only preflight and explicit write plan gate before deployment tooling; depends M01 | PLANNED; T01/T19 fail closed on mismatched device, unsupported target, low space, cancellation and timeouts | No tooling implemented; initial review 2026-12-23; operator error remains |
| AOA-F-005 / High / high | UPSTREAM UP-002/004 legacy Linux 5.4 reference; unresolved age/patch-support risk | M03/M07: inventory kernel/config/patch set, vulnerability analysis, compare supported kernel strategies, address exposed issues or gate releases | PLANNED; T02/T21 exact version/advisory review, patch evidence and documented support plan | Upstream reports legacy kernel; AoA absent, initial review 2026-12-23; high until maintained |
| AOA-F-006 / High / high | ARCHITECTURE: kernel/vendor/Android interfaces, 16 KiB page size, hardware drivers unverified; boot and app failures | M03/M04/M05/M07: reproduce pinned reference; validate binder, init, VINTF/page-size, log regressions, compare builds | PLANNED; T02/T03/T09/T11 with logs, exact build and feature scope | None; initial review 2026-12-23; incompatible HALs and driver gaps may persist |
| AOA-F-007 / Critical / high | PRD FR-010/012; COMPATIBILITY: no reliable thermal/battery validation; potential hardware damage | M04/M07: approve device-specific stop limits, power measurements and monitored lab test, stop on missing telemetry; dependency F-001 | BLOCKED; T10/T12 passed with monitored log and stop mechanism | None; initial review 2026-12-23; irreversible hardware risk |
| AOA-F-008 / High / high | UPSTREAM UP-004 and SECURITY.md: upstream experimental security posture, no AoA security implementation | M05/M06/M07: isolated lab, no personal accounts, authenticated USB debugging, disable network root/SSH, secrets/log review, SELinux enforcing before beta | PLANNED; T07/T20/T21, no unintended listener, redaction and enforcement evidence | No AoA build; initial review 2026-12-23; upstream posture not assumed safe |
| AOA-F-009 / High / high | PRD NFR-002/009: no reproducible builds, lock manifest, SBOM, signing or release procedure | M01/M03/M06: exact revision/digests, source/SBOM, least-privilege CI, signed artifact and tamper rejection, secure key custody | PLANNED; T02/T16/T21 independent build comparison, signature/digest verification and rollback | Docs only; initial review 2026-12-23; compromised dependencies remain possible |
| AOA-F-010 / Medium / high | COMPATIBILITY: additional device and modem/untethered functionality unknown; misleading claims or unsafe hardware writes | M09: separate feasibility and legal review, exact SKU test evidence, no modem/emergency or universal compatibility claim | NOT ASSESSED; T17/T18 per device prior to support declaration | None; initial review 2026-12-23; potentially infeasible |
| AOA-F-011 / Medium / high | README/initial commit: project governance needs persistent docs and validation | M00: publish canonical documents and linked validator; future maintenance rechecks | VERIFIED; T22 passed and all 13 files fetched from main matched intended contents | Local validator PASS: 12 required files, 30 requirements, 22 tests, 10 milestones, 11 findings and local links; baseline commit 0247bdb98b808b2ee24df3811d3c95cbddf44608 (all 13 remote files matched). Reviewer: ChatGPT documentation verification, 2026-12-23; future docs drift possible |

## Testing, deployments and quality gates

See TEST-PLAN.md for T01–T22, physical test obligations and data recovery. No deploy today. For each release record exact target, manifest, artifacts and digest, requirements tested, remaining limitations, release-blocker review, backup/recovery results and rollback procedure. No artifact publication/CI device access until approved; only host tests by default. Log failures at stage with no sensitive data. Follow MAINTENANCE.md for monitoring, incident response, risk triage and versioning. Security mappings: SECURITY.md; architecture/ADRs: ARCHITECTURE.md. Treat device test results as evidence bound to exact artifact/SKU and invalidate affected tests when relevant code changes.

**Next action:** M01 inventory and source/license assessment; request exact spare hardware only when needed. Then M02 non-destructive preflight and M03 host build preparation. No install instructions are qualified.

## Status history

- 2026-12-23: baseline initialized; public upstream research only; physical tests not performed. T22 local validation passed; 13/13 published files fetched and matched authored contents at baseline commit 0247bdb98b808b2ee24df3811d3c95cbddf44608. M00 and AOA-F-011 verified for documentation governance only.

## Parallel modern iPhone track (approved 2026-12-23)

| ID | Phase | Scope / PRD trace | Dependency | Status | Gate / acceptance |
|---|---|---|---|---|---|
| M10 | Research | Modern device inventory; FR-021/022/026 | F-012 | PLANNED | T23; every generation and major iOS release |
| M11 | Remote prototype | Browser Android testing; FR-025 | M10, F-012 | PLANNED | T25 on exact current iPhone |
| M12 | Local feasibility | Emulation and virtualization; FR-023/024 | M10, F-012 | PLANNED | T24; no unsupported acceleration claims |
| M13 | Unified testing | Mode-aware interface; FR-027 | M11/M12, F-012 | PLANNED | T26; unavailable modes disabled |

| ID / severity / confidence | Evidence and impact / assets | Solution / dependency / task | Status and testable acceptance | Verification evidence / reviewer-date / residual risk |
|---|---|---|---|---|
| AOA-F-012 / High / high | Modern iPhone execution modes unverified; misleading compatibility and remote access risk | M10–M13: capability inventory, isolated authenticated remote prototype, local feasibility, mode labels | OPEN; T23–T26; native support requires separate boot evidence | No implementation/tests; reviewed 2026-12-23; platform restrictions and physical access remain |

Proceed with M10 in parallel with M01; remote prototype planning need not wait for iPhone 7 hardware.

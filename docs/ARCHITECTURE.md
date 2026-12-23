# Architecture and decision records

Status: proposed; not implemented. Reference evidence and sources in UPSTREAM.md.

## Logical layers

```text
Host tooling (read-only preflight, source fetch/build, validation, diagnostics)
  -> reviewed owner-authorized boot adapter / computer-assisted boot
  -> device-specific boot environment and loader
  -> Linux kernel + device tree + initramfs
  -> isolated Android system/vendor/data storage
  -> AOSP framework / HALs / Android apps
  -> diagnostics and reversible return to iOS
```

Trust boundaries: untrusted upstream source/artifacts -> verified local build; host -> authorized device; experimental Android storage -> iOS data (separate, default deny writes); privileged debug interfaces -> isolated lab; device logs -> sanitized opt-in export. No trust assumption merely because a tool is public.

## Proposed repository layout (create only as needed)

- docs/ canonical engineering documentation and evidence; no raw device identifiers.
- scripts/ host-side preflight/build verification tools; test pure functions using mocked I/O before devices.
- manifests/ machine-readable pinned source entries and artifact digests.
- device/apple/ exact product/SKU configuration, manifests, board/kernel config; do not use generic allow-all definitions.
- kernel/ patch series with upstream pointers and complete corresponding-source strategy, not duplicate huge trees.
- boot/ reviewed adapters, privilege boundaries, no proprietary binary payloads.
- vendor/ open HAL/device integration only, with per-file provenance.
- tests/ unit/integration fixtures, Android smoke tests; test matrix in docs.
- releases/ text manifests and artifact metadata; use GitHub releases only after gates pass. No disk images, keys, user data or proprietary firmware in Git.

## Interfaces and safety gates

Device preflight returns structured result with target/version, capability observations, validation errors and safe next action. Missing fields fail closed for write authorization. Build pipeline consumes lock manifest and produces kernel/system/vendor components and checksums. Device deployment is separate from builds and disabled by default; plan, verify, confirm, apply, verify result, record redacted evidence. Never permit arbitrary paths or caller-provided executable strings; validate inputs, quote subprocess args, enforce timeouts. Storage plan must document exact boundaries and backup/recovery, not assume a dedicated APFS volume proves safety.

The reference Android image approach uses a GSI and a legacy Sandcastle kernel; an AoA-specific image or device tree is a hypothesis. Evaluate page size (16 KiB in reference), partition/image layout, binder, VINTF, HAL versioning, SELinux, and userspace compatibility. No HAL capability is advertised until functional tests pass. Assess current patchable kernel alternative in parallel.

## ADR index (proposed unless noted)

| ADR | Decision | Rationale / alternative | State / revisit trigger |
|---|---|---|---|
| ADR-001 | Native Android first, not virtualization | Product intent; virtualization does not demonstrate native boot | Accepted project direction; revisit only if goal changes |
| ADR-002 | Exact iPhone 7 iPhone9,3 first | Narrow upstream evidence; no inferred support for other variants | Proposed; confirm owned hardware and reference build |
| ADR-003 | Tethered development boot; iOS recoverability mandatory | Minimize scope and permanent changes; untethered out of initial scope | Proposed; test recovery before preview |
| ADR-004 | Reference GSI before independent AOSP device build | Isolate hardware baseline from Android build work; compare modern supported kernel | Proposed; after license and image feasibility reviews |
| ADR-005 | Pin, patch and contribute upstream; preserve notices | Avoid blind copying and diverging forks; no proprietary firmware distribution | Accepted project principle |
| ADR-006 | Host tooling defaults read-only; no automatic destructive paths | Prevent data loss and unsafe targets | Accepted safety requirement; review before any write capability |
| ADR-007 | Experimental debug profiles separate from hardened releases | Upstream dev security posture is not production quality | Proposed; enforce gates before beta |
| ADR-008 | Original AoA code license not yet chosen | Need maintainer decision and component analysis; Apache-2.0 or MIT candidate | Open; no imported code or public code release until resolved |

## Deployment and operations

No implemented deployment path. A release is bound to exact target and build manifest, has digest/signature, install prerequisites, known issues and verified rollback/recovery. Maintainer must approve physical-device operations. CI may only build/test on host or emulation without device credentials; hardware-in-loop is manual/isolated until lab is explicitly approved. Use local synthetic diagnostics; do not expose persistent root listeners. Update status and test evidence on each change.

## ADR-009: Parallel modern-device testing (accepted direction)

Native boot remains core. Separate remote Android host with authenticated TLS browser access, isolated disposable sessions and no public ADB; local emulation and documented virtualization are independent research paths. Mode selector distinguishes execution location and disables unsupported modes. Capability probe is read-only. See PRD FR-021–027 and roadmap M10–M13.

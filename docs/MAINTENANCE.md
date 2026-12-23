# Ongoing maintenance, operations and releases

This repository must remain understandable after any conversation is deleted. The canonical PRD, architecture, roadmap, compatibility, upstream register and test plan contain decisions, requirements, evidence, blockers and next steps. No outside chat is required.

## Each maintenance run

1. Retrieve current main HEAD; inspect changed files, issues, open proposed work, and relevant upstream releases/issues/security advisories. Record exact URLs/revisions, not speculation. Re-read AGENTS.md and canonical roadmap.
2. Re-check existing findings and statuses; inspect relevant source, manifest, CI and configuration actually present. Identify new risk with stable ID and complete remediation fields. Do not duplicate trackers or make cosmetic commits merely to show activity.
3. Pick highest-priority ready work. Safe documentation/research and read-only host tooling may progress. Do not modify an actual device, ship potentially destructive paths, change production settings or import unresolved-license code automatically. If a task depends on physical hardware or owner decision, mark BLOCKED and document required action.
4. Implement coherent changes, run targeted host tests and documentation validator; assess supply-chain issues, license/provenance and acceptance evidence. Fix failures. Re-evaluate affected release gates; security findings stay open until tested.
5. Update tracker, compatibility, PRD/architecture/ADR and upstream records as necessary. Make direct main commits without force, with conflict check. Verify remote HEAD/files and objective test evidence. Keep history concise; report meaningful progress and blockers, not repeated generic notes.
6. Use broad engineering/security audit as independent review, not substitute for AoA-specific work. If concurrent tasks touch same docs, fetch latest and reconcile preserved IDs before a commit. Agent runs must never claim to have worked unless evidence exists.

## Releases and rollback

Version SemVer-like experimental labels (v0.0.x research docs, v0.1.x experimental developer preview only after PRD gates). Label pre-release, exact model/host/version, expected limitations, checksums/signature, SBOM, source and notices. Separate development profiles from hardened release builds. Ensure no debug listener, personal data or proprietary binaries in distributable artifacts. Signing keys must remain under maintainer control in secure storage; no secrets committed; verify trusted signature and digest. Test artifact verification, installation, reboot, updates and recovery/rollback on exact spare device before distribution. Failure blocks release; revoke affected artifact where needed and communicate known impact without harmful device instructions. Do not tag a ROM until actual build and device evidence exists.

## Observability and support

Local opt-in sanitized diagnostics only; log stage (preflight, build, validation, boot, kernel/init/UI), error category and versions. Redact device IDs, tokens, credentials, personal data. Define deletion/retention policy for test records before collecting. No telemetry service. GitHub issues handle ordinary bugs; security reports use SECURITY.md. Monitor dependency advisories and kernel security status; responsive triage and published fixes are objectives, not guaranteed SLAs. Record release and lifecycle decision per roadmap. Lack of physical-device access is a blocker, not evidence.

## Current next action

Start M01: upstream source/revision and license inventory. M02: define read-only tooling, owner-approved lab exact SKU and recovery checklist. M03: host-only build plan and dependency lock. Stop before physical deployment until owner authorizes, backups and reviewed recovery exist.

# Upstream research, provenance and contribution tracker

Reviewed public source descriptions 2026-12-23. This is an evaluation list, not an approved lockfile or declaration that any code is imported. All exact revisions, signatures, file-level licenses, dependency licenses, corresponding source and redistribution obligations require review before reuse. Obtain legal review where rights are uncertain.

| ID | Upstream / source | Candidate role | License/provenance disposition | Next action |
|---|---|---|---|---|
| UP-001 | [Project Sandcastle](https://projectsandcastle.org/status), [utilities](https://github.com/corellium/projectsandcastle) | Historical iPhone 7 family bring-up; tools, loader, device research | Mixed components; inspect exact LICENSE and per-file notices | Inventory source and test scope; no binaries imported |
| UP-002 | [Linux Sandcastle](https://github.com/corellium/linux-sandcastle) | Kernel drivers, DTS and configuration | Linux GPL-2.0-family obligations; verify exact SPDX and corresponding source | Pin reference revision and audit patch history, security and redistribution |
| UP-003 | [Sandcastle Buildroot](https://github.com/corellium/sandcastle-buildroot) | Linux recovery/diagnostic ramdisk research | Verify Buildroot and each package's own license | Evaluate reproducible toolchain and dependency manifest |
| UP-004 | [iDroidik](https://github.com/Aisamo-fi/iDroidik), [state](https://github.com/Aisamo-fi/iDroidik/blob/main/docs/STATE.md), [build](https://github.com/Aisamo-fi/iDroidik/blob/main/docs/BUILD.md) | Newer reference Android 16 port; reproducibility, patches, documented limitations | Upstream declares MIT for original work and third-party notices; verify precise revision and files | Study changes, assess safe compatible subset; upstream reports one iPhone9,3 test, not AoA evidence |
| UP-005 | [PongoOS](https://github.com/checkra1n/PongoOS) | Boot environment reference | Verify exact repo LICENSE, dependencies and applicable distribution terms | Evaluate interface and provenance; no exploit payload imported |
| UP-006 | [palera1n](https://github.com/palera1n/palera1n) | Owner-authorized lab boot tool reference | License and bundled module terms must be checked at revision | Assess public documentation; no automatic jailbreak/credential steps |
| UP-007 | [AOSP](https://source.android.com/), [licensing](https://source.android.com/docs/setup/about/licenses), [VINTF](https://source.android.com/docs/core/architecture/vintf/objects) | Android framework, build, compatibility tests and device interface | AOSP commonly Apache-2.0, other components differ, kernel GPL; per-file review | Decide pinned Android version, source build vs reference GSI; no Google proprietary apps |
| UP-008 | [TrebleDroid](https://github.com/TrebleDroid) | Reference GSI | Verify all image sources and license/notice records; no redistribution until cleared | Identify exact image revision, digest, source and compatibility |
| UP-009 | [SwiftShader](https://github.com/google/swiftshader) | Software graphics fallback research | Verify license and third-party dependencies before use | Benchmark software rendering; no hardware acceleration claim |
| UP-010 | [iPhone Linux](https://github.com/planetbeing/iphonelinux) | Historical research only | Verify revision and license | Assess relevance, avoid legacy replication without justification |

## Observed references and limitations

Sandcastle's official beta status lists iPhone 7/7+ and iPod touch 7; support varies by function. iDroidik reports Android 16 on one iPhone9,3 with tethering, a Linux 5.4-based reference and 16 KiB page size; its state describes UI, touch, Wi-Fi and persistent storage, but many subsystems remain incomplete. It documents development security weaknesses. Read the upstream state/build/security/legal notes at pinned revision before relying on them. Neither is an AoA test or a warranty of safe installation.

## Reuse policy

1. Track source URL, revision/tag, checksum, package/file list, author/copyright, SPDX IDs, upstream license/notice and transitive dependencies. Confirm rights to modify, redistribute and satisfy corresponding-source duties; incompatible/unclear items remain blocked.
2. Prefer pinned source reference or minimal patches with provenance over copying entire repositories. Keep license notices and contributor history. Where redistribution is allowed, include notices and complete corresponding source/build instructions as required; publish source manifests and SBOM.
3. No proprietary Apple/Broadcom/Google firmware, ROMs, keys or private user data in Git, CI or releases. Any needed firmware must be handled only on the authorized owner's device under appropriate rights after review; do not assume possession permits redistribution or extraction. See [iDroidik firmware policy](https://github.com/Aisamo-fi/iDroidik/blob/main/docs/FIRMWARE-AND-LEGAL.md).
4. Audit imported source for untrusted scripts, network access, keys, permissions, device writes and known vulnerabilities. No blind download-and-execute. Use SHA-256 and signatures wherever available, pinned tooling and license-reviewed dependency locks.
5. Contribute general fixes upstream when maintainers welcome them. Maintain attribution and track upstream issue/PR URL, patch, status, decision and downstream relevance. Do not imply endorsement. No external PR submitted yet.

## Contribution / sync register

| Record | Upstream ID | Work | Status | Evidence / next |
|---|---|---|---|---|
| UCR-001 | UP-001–004 | Compare historical and current reference stacks | PLANNED | Public sources reviewed; exact revisions not locked |
| UCR-002 | UP-005–009 | Pin dependencies and complete license/security review | PLANNED | No component imported |
| UCR-003 | All | Identify useful upstream fixes after baseline | NOT ASSESSED | No patches or upstream PRs yet |

On each maintenance pass check meaningful changes to references, open bugs, releases and security advisories. Record date, URL, revision and impact only when verified; link new actionable issues to the canonical roadmap. Never auto-import upstream updates.

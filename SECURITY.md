# Security policy

AoA is research software, not a hardened or supported phone operating system. No AoA binaries or device operation are qualified yet. Do not use personal accounts, primary phones, sensitive data, public networks or emergency communications with experimental builds.

## Reporting and response

Report potential vulnerabilities privately via GitHub private vulnerability reporting if enabled. If unavailable, request a private contact method from the maintainer without posting exploit details or secrets to public issues. Include affected commit/version, anonymized exact model, impact, reproduction description and redacted logs. Do not upload proprietary firmware, credentials or device identifiers. Maintainer triages severity, opens an anonymized canonical finding, assesses affected artifacts, fixes and verifies, then publishes coordinated advisory and release/rollback guidance where appropriate. No promised response SLA or security support for current documentation-only state.

## Threat model and gates

Threats include untrusted upstream code and compromised build inputs, malicious or corrupt images, unintended device writes, writable iOS data, privilege escalation, insecure debug interfaces, secrets in logs, old kernel vulnerabilities, thermal/power failure, unauthorized device use and defective update/rollback. Mitigate with exact model allowlist, backup/recovery gates, immutable input digests and signatures, least-privilege host and CI, isolated test networks, explicit authorization, artifact signing, traceability, no default credentials, no network root ADB/SSH, no proprietary firmware redistribution, explicit dev-profile limits and SELinux enforcement before beta. No claims of equivalent Apple secure boot, encryption or Android compatibility certification.

## Control mapping (baseline, not certification)

| Framework / guidance | Applicable controls | Evidence / status |
|---|---|---|
| NIST SSDF SP 800-218 PO/PS/PW/RV | Roles, source integrity, review/tests, vulnerability response | AGENTS, PRD, roadmap; implementation pending |
| SLSA / OpenSSF Scorecard | Pin inputs/actions, least privilege, reproducible builds, provenance | M01/M03/M06, T02/T16/T21; planned |
| CWE-20/22/78/798/532 | Validate input and paths, shell injection prevention, no hardcoded credentials, no sensitive logs | M02/M05/M07, T01/T19/T20/T21; not assessed in source yet |
| Android platform security, VINTF/VTS/AOSP guidance | HAL compatibility, debug and SELinux policies, supported patch strategy | M07, T07/T11/T21; planned |
| CIS host benchmark applicable to actual lab OS | Minimize privileges and exposed interfaces | Host not selected; assess per OS, no claim |
| OWASP MASVS/MSTG where Android app components exist | Storage, network, platform, privacy and build security | No app implemented; scope at M07 |
| OWASP ASVS/Top 10 | Web/API only if AoA later introduces service | Not applicable to current documentation/native port |

Never bypass ownership/account locks, collect other people's data, or expand device scope without authorization. Current canonical security findings and verification statuses: [implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md).

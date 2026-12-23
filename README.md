# Android on Apple (AoA)

**Apple Hardware. Android Freedom.**

An independent open-source project to enable native Android on Apple hardware through community-driven research, hardware enablement and system development.

**Status: research / pre-alpha.** No AoA boot image, installer, supported device or verified hardware capability exists yet. Do not install unverified software on a primary phone.

## Start here

- [Product requirements (PRD)](docs/PRD.md) — canonical scope and acceptance criteria.
- [Implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md) — canonical milestones, findings and verification tracker.
- [Architecture and decisions](docs/ARCHITECTURE.md)
- [Upstream inventory and reuse policy](docs/UPSTREAM.md)
- [Device compatibility](docs/COMPATIBILITY.md)
- [Test and recovery plan](docs/TEST-PLAN.md)
- [Maintenance and release process](docs/MAINTENANCE.md)
- [Security policy](SECURITY.md) and [contributor guidance](CONTRIBUTING.md)
- [Agent instructions](AGENTS.md) — read first when resuming work.

## Goal

Bring a maintainable, native AOSP-based Android experience to compatible, user-owned Apple devices. First reproduce a reversible, tethered boot on a spare iPhone 7; then improve stability, hardware integration and security before considering additional devices.

AoA will build on compatible public upstream research, not claim ownership of it. Each reused component must retain its own license, notices and contributors. No proprietary firmware, personal device data or third-party signing keys will be hosted.

Independent project; not affiliated with or endorsed by Apple, Google, Corellium or upstream maintainers. Product names identify compatibility targets. See [upstream policy](docs/UPSTREAM.md) for attribution and license review. The project license for original contributions remains a maintainer decision; no third-party code has been imported.

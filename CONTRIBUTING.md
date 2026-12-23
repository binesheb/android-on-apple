# Contributing

Start with [AGENTS.md](AGENTS.md), [PRD](docs/PRD.md), [roadmap](docs/IMPLEMENTATION-ROADMAP.md) and [upstream policy](docs/UPSTREAM.md). Open an issue for feature requests, bugs and research proposals with exact model/Android/iOS version, evidence, affected requirement/finding and acceptance criteria. No raw personal logs, firmware or credentials. Discuss intended reuse and licensing before submitting code; the original-code license remains pending. Do not presume permission to import code without review.

Maintainer-directed changes are made on main with a verified, non-forced update; external contributors should discuss changes with the maintainer and obtain guidance before proposing code. Upstream projects retain their own contribution rules, licenses and credit. Record origin and exact commit, license, notices and reason for each patch.

Run `python3 scripts/check_docs.py` for documentation. Include tests for changed behavior, distinguish host/mock/physical results, and update PRD traceability, tracker and capability claims. Do not represent an upstream success as an AoA device test. No public release without passed relevant gates. Vulnerabilities follow [SECURITY.md](SECURITY.md).

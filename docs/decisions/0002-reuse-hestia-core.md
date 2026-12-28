# 0002 — Reuse the Rust core

**Accepted.** Reuse existing pairing, protocol and session behavior. The initial integration baseline is [Open-Pantheon/hestia at 2badcaa](https://github.com/Open-Pantheon/hestia/tree/2badcaacdfa44985be685392c09da564828db774), matching the preserved fork. Use the full Git revision in Cargo dependencies and review upgrades explicitly.

Test `hestia-core` and `hestia-stream` independently of Slint. Check upstream workspace patches and target support before linking. Prefer local adapters. Isolate unavoidable core changes in the fork and pin the resulting revision.

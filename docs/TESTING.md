# Validation plan

Run `bash -n scripts/env.sh` and `python3 scripts/check-docs.py` from the root. CI runs the same checks. Add application tests as each candidate becomes buildable.

## Experiment sequence

Run each row for both [Flutter](../experiments/flutter-tizen/README.md) and [Web](../experiments/web-wasm/README.md) before moving on. Record candidate, Git revisions, tools, target, procedure, expected and observed behavior, privilege level and sanitized evidence. Use pass, fail, blocked or unmeasured. Link the corresponding issue. Stop a path only for a documented [eliminating condition](decisions/0004-technology-evaluation.md).

| ID | Evidence required on the QEF1 |
| --- | --- |
| 01 | Record build, signature, installation and visible launch separately. Verify model group and firmware. |
| 02 | Pass a value to Rust and verify its return in the UI. Record ABI and library loading. |
| 03 | Exchange TCP and UDP traffic directly on the LAN. Verify discovery and the actual session transport requirements. |
| 04 | Feed the same local H.264 1080p60 sample without B-frames. Confirm hardware decode and frame delivery independently of Hermes. |
| 05 | Play stereo Opus, measure A/V offset, interrupt audio and check recovery. |
| 06 | Check remote and gamepad events, reserved keys, disconnect, neutral input and reconnect. |
| 07 | Pair, launch, play with sound and controls, disconnect and resume directly with Hermes. |
| 08 | Run the [comparison](benchmarks/methodology.md) and record an architecture decision. |

Use the emulator for layout, focus and navigation checks. Require physical verification for hardware decode, controller input, latency and performance.

## MVP regressions

Test two hosts, changed IP, changed certificate, absent secure storage, offline wake and canceled pairing. Confirm isolation of favorites, history and overrides. Test both languages, startup focus, scrolling, dialog return, contextual actions, remote quit cancellation and Home/resume.

Interrupt the LAN briefly and for longer than 30 seconds. Verify cancel, timeout, preservation of the game and resumption. Test audio loss while video plays. Remove the controller with a held button. Review exported reports for sensitive data with synthetic credentials.

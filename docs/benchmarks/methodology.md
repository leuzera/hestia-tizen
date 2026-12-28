# Comparing clients on the QEF1

These are acceptance targets. No TV measurements have been collected.

1. Use release builds, the same TV firmware, picture mode, controller, host, Hermes version, game sequence, fixed bitrate and stereo track. Start on Ethernet. Report Wi-Fi separately.
2. Use 1920×1080 H.264 at 60 fps without B-frames. Record build hashes, decoder path, buffering, warm-up, memory over time and sample count. Alternate candidate order between repeated runs.
3. Measure unique presented frames per elapsed second, dropped frames divided by expected frames, decoder input to output time and absolute A/V offset using synchronized markers. Track network RTT separately.
4. Film the physical button and visible response together at 120 or 240 fps. Count intervals from actuation to first visible response and multiply by `1000 / camera_fps` for milliseconds. Report sample size, median, p95 and camera resolution (8.33 or 4.17 ms per frame). Internal timings cannot establish input-to-screen latency.

| Metric | Target |
| --- | --- |
| Average presented FPS | ≥ 59 |
| Input to screen | median ≤ 50 ms, p95 ≤ 80 ms |
| Decode p95 | ≤ 16.67 ms |
| Frame loss | < 1% |
| Absolute A/V offset | ≤ 50 ms |
| Stability | 30 continuous minutes, zero crashes or hangs |

For each run report results alongside targets, limitations and missing values. Mark unavailable data unmeasured. Repeat inconclusive comparisons; a single 120 fps camera interval exceeds the preference margin.

## Decision

Apply [mandatory capabilities](../decisions/0004-technology-evaluation.md) first. If both qualify, prefer Flutter when it meets the targets, its median is at most 5 ms slower than Web, the drop-rate difference is at most 0.5 percentage points, and stability is comparable without sustained memory growth. Review variability and measurement uncertainty before deciding. If one survives, verify its targets independently. Escalate missing evidence or unmet targets for review.

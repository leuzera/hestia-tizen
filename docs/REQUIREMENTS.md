# MVP acceptance requirements

The [user journey](PRODUCT.md) and [performance targets](benchmarks/methodology.md) are part of acceptance.

## Hosts and identity

- Connect directly to Hermes on the LAN. Support mDNS, IP and hostname entry. Associate pairing, history and favorites with the host identity across address changes.
- Pair multiple hosts by PIN. Pin the paired server certificate; reject unexpected changes and require explicit re-pairing. Protect the client key in platform secure storage. If unavailable, keep it only in memory and explain why pairing expires.
- Support Wake-on-LAN on compatible hosts. Preserve distinct libraries and settings.

## Playback and controls

- Start with hardware H.264 at 1920×1080, 60 fps, stereo Opus, SDR, fixed user-adjustable bitrate and a low-latency preset. Offer advanced resolution, frame rate, bitrate and codec options limited to supported values. Host overrides take precedence over global defaults. Calibrate buffering on the TV.
- Use the gamepad for play. On removal, send neutral axes and button releases immediately, keep video running, show a warning and accept reconnection.
- On unexpected network loss, show a cancelable reconnect attempt for at most 30 seconds. On failure, return to the library without ending the remote game. Recover audio independently with a discreet notification.
- On backgrounding, stop transport and release media resources when lifecycle events permit. Keep the remote game alive and offer resume on return.

## Diagnostics and privacy

Keep the overlay off by default. Basic mode shows FPS, bitrate, RTT, resolution and codec. Advanced mode adds packet loss, decode time, dropped frames, host processing time, audio buffer and jitter where available. Label unavailable values explicitly.

Keep logs local. Provide a last-session report and manual sanitized export only. Exclude credentials, keys, addresses and personal or device identifiers. Never send diagnostic data automatically.

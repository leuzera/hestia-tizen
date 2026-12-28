# Reference TV: Samsung QEF1

The [Brazilian QEF1 family](https://www.samsung.com/br/tvs/qled-tv/qef1-55-inch-qled-4k-smart-tv-qn55qef1agxzd/) has a 4K 60 Hz panel. The 2025 generation shipped with Tizen 9.0 and [Chromium M120](https://developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html).

Check the actual firmware and `webapis.productinfo.getModel()` against [Samsung's model groups](https://developer.samsung.com/smarttv/develop/specifications/tv-model-groups.html). The listing for QE1F alone does not establish the QEF1 group. Keep unique identifiers private.

The [2025 video tables](https://developer.samsung.com/smarttv/develop/specifications/media-specifications/2025-tv-video-specifications.html) support investigating 1080p60. Verify public API access, sustained playback, controller input and latency on the physical device.

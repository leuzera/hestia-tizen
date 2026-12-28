# Flutter-Tizen

[Flutter-Tizen](https://github.com/flutter-tizen/flutter-tizen) supports Samsung TVs from 2021. Use the .NET host for the TV package; see [platform limitations](https://github.com/flutter-tizen/flutter-tizen/wiki/Limitations) and [publishing](https://github.com/flutter-tizen/flutter-tizen/blob/main/doc/publish-app.md).

Verify Rust library packaging and loading through Dart FFI on the actual TV. Treat decoder access as a separate gate. Samsung documents a Partner privilege for [ESPlayer](https://developer.samsung.com/smarttv/develop/api-references/tizenfx-tv-api-references/tizen.tv.multimedia/esplayer-class.html). Identify a publicly accessible hardware path for compressed frames before committing to Flutter. Record any permission failure and the exact API tested.

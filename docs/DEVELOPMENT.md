# Linux development

Install SDKs outside the checkout. The following layout is the initial Linux x86-64 baseline. Run `source scripts/env.sh` from the repository root in Bash or Zsh for each session. Set `TIZEN_SDK` first if your SDK lives elsewhere.

## Tizen and Flutter

1. Install Tizen Studio under `~/tizen-studio` with TV and Samsung Certificate extensions. Follow the [Flutter-Tizen SDK requirements](https://github.com/flutter-tizen/flutter-tizen/blob/main/doc/install-tizen-sdk-old.md) for NativeCLI, GCC 9.2 and the IoT-Headed 6.0 rootstrap. Keep the existing author key and back it up securely.
2. Install the .NET SDK under `~/.dotnet` (baseline 10.0.405). Provide `zip`, `unzip`, `make`, CMake and Ninja. The setup script includes `~/Development/tizen-tools/bin` for user-local tools. The baseline uses CMake 4.5.2 and Ninja 1.13.2.
3. Clone [Flutter-Tizen](https://github.com/flutter-tizen/flutter-tizen) to `~/Development/flutter-tizen`. Check out `c4ba92f671c599550d677777cde50c43fa4bfe44`. Run `flutter-tizen --version` to bootstrap Flutter 3.50.1 and Dart 3.14.0, then `flutter-tizen doctor -v`. Inspect the Tizen section specifically.

If the Tizen Studio installer on CachyOS reports `libncurses6`, `libpython3.8` and `python3.8`, the native setup is incomplete. Use a supported SDK host or install compatible prerequisites through the OS administrator. Avoid substituting incompatible library versions.

## Rust and WebAssembly

Install Rust via rustup. Use `rustup toolchain install 1.95.0 --profile minimal` and `rustup target add --toolchain 1.95.0 wasm32-unknown-emscripten`.

Use separate shells for the two SDKs:

- **Host check:** clone [emsdk](https://github.com/emscripten-core/emsdk) at `8a318c8b9a41a21936328f0fdff3498d46b7b518` to `~/Development/emsdk`. Run `./emsdk install 7.0.5` and `./emsdk activate 7.0.5` there. Source `~/Development/emsdk/emsdk_env.sh` to test Rust output in Node.
- **Samsung TV extensions:** extract [Samsung's Linux bundle](https://developer.samsung.com/smarttv/develop/extension-libraries/webassembly/download.html) 1.39.4.7 under `~/Development/samsung-emsdk`. In `emscripten-release-bundle/emsdk`, run `bash emsdk activate latest-fastcomp --embedded` once and `source ./emsdk_env.sh` per session. The legacy compiler needs `libxml2.so.2`. If installed locally, export `LD_LIBRARY_PATH="$HOME/Development/samsung-emsdk/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"` in this shell only. Check `emcc --version` and compile a minimal fixture before using Samsung extensions.

## Physical TV

Follow [Samsung's device guide](https://developer.samsung.com/smarttv/develop/getting-started/using-sdk/tv-device.html). Connect the computer and TV to the same LAN. Enable Developer Mode with the computer's LAN IP and restart the TV. Use `sdb connect "$TV_IP"` and `sdb devices`. Confirm the designated target is in `device` state before `sdb -s "$SERIAL" capability`.

Check `tizen security-profiles list`. Verify that the Samsung distributor certificate covers this TV in Certificate Manager. Keep credentials outside Git. A successful local signature alone cannot confirm installation permission.

For a local signing check, create a temporary directory and choose an installed profile from `tizen list web-project`. Example with the 10.0 CLI template:

```sh
work=$(mktemp -d)
tizen create web-project -n SigningCheck -p tv-samsung-10.0 -t BasicEmptyProject -- "$work"
tizen build-web -- "$work/SigningCheck"
tizen package -t wgt -s "$PROFILE" -- "$work/SigningCheck/.buildResult"
```

This template tests packaging only. Use [the experiment plan](TESTING.md) for actual candidate validation.

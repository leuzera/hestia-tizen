# Architecture under evaluation

Both candidates should expose host discovery, pairing, library and session operations from `hestia-core`. Evaluate `hestia-stream` for compressed media delivery. Keep transport and session state outside the UI. Determine frame ownership, timing and input routing experimentally.

| Candidate | UI and bridge | Proposed media path | First risks |
| --- | --- | --- | --- |
| [Flutter-Tizen](../research/flutter-tizen.md) | Dart FFI to Rust, .NET TV host | Platform integration with a public elementary stream decoder | Library loading and API privileges |
| [Web](../research/web-wasm.md) | TypeScript and Rust/WASM | Samsung WASM Player | Sockets, threads and ABI compatibility |

Neither path has passed TV validation. Keep media and input observations separate. A successful widget launch says nothing about decoder latency.

## Accepted decisions

1. [Independent repository](../decisions/0001-independent-project.md)
2. [Reuse the Rust core](../decisions/0002-reuse-hestia-core.md)
3. [Direct LAN connection](../decisions/0003-direct-hermes-connection.md)
4. [Technology evaluation](../decisions/0004-technology-evaluation.md)

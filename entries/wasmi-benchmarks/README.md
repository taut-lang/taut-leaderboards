# `wasmi-labs/wasmi-benchmarks` — `wasmvm` WebAssembly 3.0 Leaderboard Pack

Upstream-aligned, reproducible **WebAssembly 3.0** execution & cold-startup benchmark pack for [`wasmi-labs/wasmi-benchmarks`](https://github.com/wasmi-labs/wasmi-benchmarks) showcasing [`taut-lang/wasmvm`](https://github.com/taut-lang/wasmvm) — a formally verified, zero-GC WebAssembly 3.0 + Component Model + WASI Preview 1/2/3 runtime written in **Pure Taut** (`2.20 MiB` binary, `18,717` proofs verified, `82,374/82,374` Wasm 3.0 spec assertions passing).

> **Zero Checked-in Binary Policy**: Only human-readable UTF-8 `.wat` modules are stored under `wat/`; `.wasm` binaries are assembled deterministically at benchmark time via `wasm-tools parse` (or `wat2wasm`).

## Included Benchmark Modules (`9/9` Verified `wasmvm validate --profile core3` PASS)

### A. Official `wasmi-labs/wasmi-benchmarks/res/wat/*.wat` Suite (`7/7` Verbatim)
1. `wat/counter-local.wat` (`run(1_000_000) -> 0`)
2. `wat/counter-param.wat` (`run(1_000_000) -> 0`, multi-value/block-param loop)
3. `wat/counter-global.wat` (`run(500_000) -> 0`, mutable global hot loop)
4. `wat/fibonacci-rec.wat` (`run(30) -> 832040`, recursive `i64` calls)
5. `wat/fibonacci-iter.wat` (`run(2_000_000) -> -1304923961914223931`, `u32=120918725`)
6. `wat/fibonacci-tail.wat` (`run(2_000_000) -> -1304923961914223931`, `u32=120918725`, **Wasm 3.0 `return_call` tail recursion**)
7. `wat/bulk-ops.wat` (`run(5_000) -> 0`, `memory.fill` + `memory.copy` bulk memory)

### B. Companion Deterministic Linear-Memory & IEEE-754 Compute Modules (`2/2`)
8. `wat/sieve-primes.wat` (`run(500_000) -> 41538`, Sieve of Eratosthenes byte-memory loop)
9. `wat/matmul-f64.wat` (`run(96) -> 42468010`, strict IEEE-754 `96 x 96` FP64 matrix multiply with exact dyadic checksum)

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)
- **WasmVM**: `main@60bf430` (`18,717` proofs verified; `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max vs Wasmtime 48.0.1, Bun 1.2.21, Node v24.10.0, Deno 2.9.6)

See [`RESULTS.md`](RESULTS.md) for the complete warm in-process execution table, native code sizes, cold CLI startup + peak RSS table, and honest notes.

- **9 / 9 (`100%`) Exact Return-Value Parity** across all 6 runtimes (`wasmvm` Tier-2, `wasmvm` Tier-1, `wasmvm` Interpreter, `Wasmtime 48.0.1`, `Bun 1.2.21`, `Node.js v24.10.0`, `Deno 2.9.6`).
- **9 / 9 Clean Sweep Over Wasmtime 48.0.1 on Cold End-to-End CLI (`--no-cache` vs `-C cache=n`)**: **`1.08x–1.78x` faster** (`5.75–10.50 ms` vs Wasmtime `8.45–12.02 ms`), **`3.7x–4.2x` less peak RSS** (`2.86–3.42 MiB` vs Wasmtime `11.59–12.55 MiB`), and **`21.0x` smaller CLI binary** (`2.20 MiB` vs Wasmtime `46.28 MiB`).
- **#1 Warm In-Process Latency on 5/9 Workloads**:
  - `fibonacci-tail (2M)` (Wasm 3.0 `return_call`): **`wasmvm --tier 2` = `0.552 ms` (`88 B` code)** — **14.7x faster than Bun (`8.097 ms`)**, **1.20x faster than Node (`0.662 ms`) & Deno (`0.664 ms`)**!
  - `counter-local (1M)`: **`wasmvm --tier 2` = `0.257 ms` (`12 B` native ARM64 code)** — beats Node (`0.276 ms`), Deno (`0.268 ms`), and Bun (`0.363 ms`).
  - `bulk-ops (5k)`: **`wasmvm --tier 2` = `0.495 ms`** — #1 vs Bun (`0.505 ms`), Deno (`0.513 ms`), Node (`0.525 ms`).
  - `sieve-primes (500k)`: **`wasmvm --tier 2` = `0.518 ms`** — #1 vs Deno (`0.534 ms`), Node (`0.538 ms`), Bun (`0.550 ms`).
  - `fibonacci-iter (2M)`: **`wasmvm --tier 1` = `0.552 ms`** — #1 vs Node (`0.561 ms`), Bun (`0.579 ms`), Deno (`0.963 ms`).

## Local Reproduction

```bash
for f in wat/*.wat; do
  base=$(basename "$f" .wat)
  wasm-tools parse "$f" -o "/tmp/${base}.wasm"
  wasmvm validate --profile core3 "/tmp/${base}.wasm"
done
wasmvm bench --backend native --tier 2 --export run --warmup 2 --samples 7 --calls 1 /tmp/fibonacci-tail.wasm 2000000
wasmvm run --backend native --tier 1 --no-cache --export run /tmp/sieve-primes.wasm 500000
```

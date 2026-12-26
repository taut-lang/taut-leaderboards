# `wasmi-labs/wasmi-benchmarks` — `wasmvm` WebAssembly 3.0 Leaderboard Pack

Upstream-aligned, reproducible **WebAssembly 3.0** execution & cold-startup benchmark pack for [`wasmi-labs/wasmi-benchmarks`](https://github.com/wasmi-labs/wasmi-benchmarks) showcasing [`taut-lang/wasmvm`](https://github.com/taut-lang/wasmvm) — a formally verified, zero-GC WebAssembly 3.0 + Component Model + WASI Preview 1/2/3 runtime written in **Pure Taut** (`2.20 MiB` CLI + **`2.37 MiB` embeddable `libwasmvm.a`** C-ABI with 14 `@ffi.export` symbols, `26,013` vm proofs, `72/72` Kova tests `live=0`, Lean 4 Section 18 `0 sorry`/`0 axiom`, `82,374/82,374` Wasm 3.0 spec assertions passing).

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
- **WasmVM**: pinned `main@60bf430`; Wave-5 staged branch `perf/tier2-wasmi-sweep-and-cabi@a2ecc28` (`libwasmvm.a` `2.37 MiB`, 14 C-ABI exports, `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max: Wave-5 `wasmvm@a2ecc28` vs Wasmtime 48.0.1, Bun 1.2.21, Node v24.10.0, Deno 2.9.6)

See [`RESULTS.md`](RESULTS.md) for the complete warm CLI & C-ABI execution table, native code sizes, cold CLI startup + peak RSS table, and CoreMark results.

- **9 / 9 (`100%`) Exact Return-Value Parity** across all runtimes + **9 / 9 Clean Sweep Over Wasmtime 48.0.1 on Cold CLI** (`1.08×–1.78×` faster, `3.7×–4.2×` less RSS, `21.0×` smaller binary).
- **`matmul-f64 (96)` Tier-2 Breakthrough**: **`0.298 ms` CLI / `0.266–0.298 ms` C-ABI** (**`2.06×` faster** vs Wave-4 `0.614 ms`) — beats **`wasmvm` Tier-1 (`1.51×`)**, **Node V8 (`1.29×`)**, **Bun (`1.42×`)**, and **Deno (`1.72×`)**!
- **`fibonacci-rec (30)`**: **`1.448 ms` CLI / `1.275–1.323 ms` C-ABI** (**`1.41–1.54×` faster** via Accumulator TRE, beating Deno `1.756 ms` and Node V8 `2.339 ms`).
- **`counter-global (500k)`**: **`20 B` native code (`-44%`)**, `0.129–0.145 ms` C-ABI beating Bun (`0.193 ms`).
- **`fibonacci-tail (2M)`**: **`0.577 ms` CLI / `0.516–0.699 ms` C-ABI (`88 B`)** — **`14.7×` faster than Bun (`8.466 ms`)**!
- **CoreMark (`--nice 10`)**: **`54,686` iter/s** (`+34.5%` vs `7a8fe0d` `40,661`, matching `55,127` warm / `56,094` nice-0 peak).
- **Embeddable `libwasmvm.a` (`2.37 MiB`, 14 `@ffi.export` C-ABI symbols)**: Verified via C host harness across all 9 Wasmi workloads (`live=0`), ready for upstream `wasmi-labs/wasmi-benchmarks` integration once tagged release lands.

## Local Reproduction

```bash
for f in wat/*.wat; do
  base=$(basename "$f" .wat)
  wasm-tools parse "$f" -o "/tmp/${base}.wasm"
  wasmvm validate --profile core3 "/tmp/${base}.wasm"
done
wasmvm bench --backend native --tier 2 --export run --warmup 2 --samples 7 --calls 1 /tmp/matmul-f64.wasm 96
wasmvm run --backend native --tier 1 --no-cache --export run /tmp/sieve-primes.wasm 500000
```

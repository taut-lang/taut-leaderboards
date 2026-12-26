# `wasm3/wasm-coremark` — `wasmvm` Tier-2 Native Wasm VM Submission

Upstream-ready submission package for [`wasm3/wasm-coremark`](https://github.com/wasm3/wasm-coremark) showcasing [`taut-lang/wasmvm`](https://github.com/taut-lang/wasmvm) — a formally verified, zero-GC WebAssembly 3.0 + WASI Preview 1/2/3 runtime written in **Pure Taut** with a **Kova Tier-2 Optimizing JIT** (`--tier 2`) and a **100% L0Fast-verified ARM64 Tier-1 JIT** (`--tier 1`).

> **Release Pinning Status (Pre-PR Gate)**:
> `wasmvm` is currently tracked at `wasmvm=pending-release` (measured on `refactor/zero-int-ptrs` commit `57b6f67`, pending merge & tagged GitHub Release). Once `taut-lang/wasmvm` publishes its pinned multi-platform GitHub Release, bump `WASMVM_REF` / tarball SHA-256 in [`Dockerfile`](Dockerfile) and open the upstream PR against `wasm3/wasm-coremark`.

## Upstream Contract & Binary Verification (`wasm3/wasm-coremark`)

`wasm3/wasm-coremark` builds official **CoreMark 1.01** (`eembc/coremark@1f483d5b8316753a742cbf5590caf5bd0a4e4777`) via `wasi-sdk 34.0` (`clang 23.1.0-wasi-sdk -O3`) with the **Lime1 + tail-call** feature set (`mutable-globals`, `multivalue`, `sign-ext`, `nontrapping-fptoint`, `bulk-memory-opt`, `extended-const`, `call-indirect-overlong`, `tail-call`):

| Official Upstream Artifact | Size | SHA-256 | Interface |
|---|---:|---|---|
| `coremark.wasm` | `39,582 B` | `5acb1c0e9c73b468072b575859462d10b0b6686107d9996edf53567d2978846c` | WASI Preview 1 CLI app (auto-calibrating `>= 10s` run, or explicit `seed1 seed2 seed3 iters`) |
| `coremark-minimal.wasm` | `12,540 B` | `054c0e85e211761087f33372cb5415eab09989842813c2d6dee13c316ccc754b` | Bare Wasm module importing `u64 env.clock_ms()` and exporting `f32 run()` |

## CLI Invocation (`wasm3/wasm-coremark` README Snippet)

```sh
# WasmVM (Tier-2 Kova Optimizing JIT, default persistent .twc cache)
wasmvm run --wasi --backend native --tier 2 coremark.wasm

# WasmVM (cold no-cache Tier-2 run)
wasmvm run --wasi --backend native --tier 2 --no-cache coremark.wasm

# WasmVM (Verified ARM64 Tier-1 JIT — standalone 2.21 MiB binary, zero libkova dependency)
wasmvm run --wasi --backend native --tier 1 coremark.wasm

# Explicit CoreMark parameters (performance / validation runs)
wasmvm run --wasi --backend native --tier 2 coremark.wasm 0x0 0x0 0x66 60000
wasmvm run --wasi --backend native --tier 2 coremark.wasm 0x3415 0x3415 0x66 60000
```

## Formal Verification & Architecture Summary (`D-84` Zero-Benchmark-Hack)

- **Formal Proofs (`taut check`)**: **18,792 machine-checked proofs** compiled with Kova `-O3` (`7,198 .nsw / 3,413 .ovf` ops, `380` tailcalls), zero host GC pauses (Perceus RC `live=0`).
- **A-08 / A-09 Universal Lock-CFG & Effect-Coloring Verified**: 33 leaf lock/futex/atomic/fence primitives annotated `@mem.no_heap`, universal `-O0` KIR lock-held non-reentrancy audit + two-sided `-O0`/`-O2` effect-coloring & cold-bloat gate (`12` positive/negative controls), plus `Protocol 7 ShmTeardownProtocol` model-checked with fault-injected negative control.
- **Machine-Checked Lean 4 Tier-2 JIT Proofs (`0 sorry`)**: `proofs/lean4/WasmInterpJitEquiv.lean` proves Tier-2 `u32_max` propagation, `(a ^ b) == 0 <-> a == b` / `(a - b) == 0 <-> a == b` fusion, and small `br_table` range-guard equivalence (plus Negative Controls 21 & 22).
- **100% Official Wasm 3.0 Spec Parity**: **82,374 / 82,374 assertions (100.00%)** across all 12 official WebAssembly specification suites (including Lime1 + `tail-call`), 72/72 WASI Preview 1, 15/15 `wasi-threads`, and 153/155 WASI Preview 2/3 components.
- **Minimal Audited Native TCB**: **0 C files** in core, engine, JIT compilers, memory/atomics, and WASI Preview 1/2/3 (`1` audited 345-LOC C11 platform shim `platform/native/wx_shim.c` exclusively for OS `SIGSEGV`/`SIGBUS` guard-page trap recovery, W^X `MAP_JIT` sealing, and POSIX `poll(2)`/`dlopen`).
- **Zero Benchmark Hacks (`D-84`)**: All Tier-2 optimizations (sound `u32_max` tracking, `cond_i1` propagation across locals, algebraic compare/branch fusion, Ball-Larus static loop hints, bounded pure leaf inlining) are general Wasm-to-KBC passes verified against 100% Core 3.0 spec tests.

## Measured Headline Summary (Apple M4 Max)

See [`BENCHMARK.md`](BENCHMARK.md) for the complete apples-to-apples report (including cold startup latency, peak RSS, binary sizes, and every individual run).

- **`wasmvm --tier 2` (Kova Optimizing JIT)**: **55,126.79 iter/s** warm (`3.25 MiB` peak RSS, `26 ms` startup) / **55,074.35 iter/s** cold median (peak **55,099.18**, `20.62 MiB` cold RSS, `Correct operation validated`) on official `coremark.wasm`, **2.21 MiB** CLI binary (`2,321,576 B`).
- **Beats every host baseline tested on the exact same machine**: faster than **Bun 1.2.21 JSC OMG** (`53,666.39`, `43.06 MiB` RSS), **Node.js v24.10.0 V8 TurboFan** (`51,452.36`, `49.92 MiB` RSS), **Wasmtime 48.0.1 Cranelift** (`50,775.48`, `25.97 MiB` RSS), and **Deno 2.9.6 V8 15.0** (`46,820.13`, `54.05 MiB` RSS).
- **Wasmer 7.3.0 (`--cranelift` & `--enable-all`)**: fails to validate official upstream `coremark.wasm` because upstream builds with `-mtail-call` (`No backends support the required features`).

## Local Reproduction (Docker)

```bash
docker build -t wasmvm-coremark entries/wasm-coremark
docker run --rm wasmvm-coremark
```

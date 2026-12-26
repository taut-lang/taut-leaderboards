# `wasm3/wasm-coremark` — Apples-to-Apples Benchmark Report (`wasmvm` vs Host Baselines)

All measurements below were collected sequentially on a quiet Apple M4 Max machine on the **exact official `wasm3/wasm-coremark` binaries** (built with `wasi-sdk 34.0` / `clang 23.1.0-wasi-sdk -O3` with Lime1 + `-mtail-call`), under strict `D-84` Zero-Benchmark-Hack rules and 100% CoreMark CRC validation.

## Hardware, OS & Official Artifact Hashes

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **OS**: macOS 27.0.1 (`26A434`)
- **Official Upstream Binaries** (`https://wasm3.github.io/wasm-coremark/`):
  - `coremark.wasm` (`39,582 B`, SHA-256 `5acb1c0e9c73b468072b575859462d10b0b6686107d9996edf53567d2978846c`) — WASI Preview 1 CLI benchmark
  - `coremark-minimal.wasm` (`12,540 B`, SHA-256 `054c0e85e211761087f33372cb5415eab09989842813c2d6dee13c316ccc754b`) — bare module (`env.clock_ms` + `run()`)
- **Measured Runtimes (installed on the same host)**:
  - **`wasmvm`** (`taut-lang/wasmvm` `refactor/zero-int-ptrs@57b6f67`, built with `taut build --backend kova --opt O3`, `18,792` proofs verified, `libkova.dylib` dynamically loaded via `dlopen` for `--tier 2`)
  - **`wasmtime`** `48.0.1` (`7bac2c277`, Cranelift)
  - **`wasmer`** `7.3.0` (Cranelift; tested default and `--enable-all`)
  - **`Bun`** `1.2.21` (JavaScriptCore OMG, running upstream `coremark-minimal.mjs`)
  - **`Node.js`** `v24.10.0` (V8 TurboFan, running upstream `coremark-minimal.mjs`)
  - **`Deno`** `2.9.6` (V8 `15.0.245.2-rusty`, running upstream `coremark-minimal.mjs`)
  - Note: `wasm3` is not installed on this host and is omitted rather than extrapolated.

## Head-to-Head CoreMark 1.01 Score, Footprint & Cold Startup

All full runs executed sequentially under identical process priority (`nice 10`); median of 3 runs reported where multi-run samples were collected. Peak RSS measured via `/usr/bin/time -l`. Startup / cold compile latency measured via 1-iteration WASI validation (`coremark.wasm 0x3415 0x3415 0x66 1`).

| Runtime | Target Binary | CoreMark 1.01 (`iter/s`, median / peak) | CRC Valid | Wall Time | Peak RSS | Startup (1-iter) | CLI Binary Size |
|---|---|---:|:---:|---:|---:|---:|---:|
| **`wasmvm` (`--tier 2`, warm `.twc` cache)** | `coremark.wasm` | **55,126.79** | PASS | 21.97 s | **3.25 MiB** (`3.41 MB`) | **26 ms** | **2.21 MiB** (`+17.87 MiB` opt `libkova`) |
| **`wasmvm` (`--tier 2 --no-cache`, cold Kova JIT)** | `coremark.wasm` | **55,074.35** (peak **55,099.18**) | PASS | 22.37 s | **20.62 MiB** (`21.63 MB`) | 406 ms | **2.21 MiB** (`+17.87 MiB` opt `libkova`) |
| `Bun 1.2.21` (JavaScriptCore OMG) | `coremark-minimal.wasm` | 53,666.39 (peak 53,784.47) | PASS | 22.58 s | 43.06 MiB (`45.15 MB`) | — | 56.78 MiB |
| `Node.js v24.10.0` (V8 TurboFan) | `coremark-minimal.wasm` | 51,452.36 (peak 51,645.62) | PASS | 23.57 s | 49.92 MiB (`52.35 MB`) | — | 112.12 MiB |
| `Wasmtime 48.0.1` (`-C cache=n`, Cranelift) | `coremark.wasm` | 50,775.48 (peak 50,892.94) | PASS | 23.87 s | 25.97 MiB (`27.23 MB`) | 55 ms | 46.28 MiB |
| **`wasmvm` (`--tier 1 --no-cache`, ARM64 T1 JIT)** | `coremark.wasm` | **48,851.98** | PASS | 14.52 s | **5.58 MiB** (`5.85 MB`) | **30 ms** | **2.21 MiB** (standalone, zero `libkova`) |
| `Deno 2.9.6` (V8 15.0) | `coremark-minimal.wasm` | 46,820.13 | PASS | 15.30 s | 54.05 MiB (`56.67 MB`) | — | 118.87 MiB |
| `Wasmer 7.3.0` (`--cranelift` / `--enable-all`) | `coremark.wasm` | **FAILED** (no `tail-call` backend support) | N/A | — | — | — | 60.33 MiB |

### Raw Individual Run Samples (`Iterations/Sec`)

| Runtime | Run #1 | Run #2 | Run #3 | Median |
|---|---:|---:|---:|---:|
| **`wasmvm` (`--tier 2 --no-cache`)** | `54,983.50` | `55,099.18` | `55,074.35` | **`55,074.35`** |
| **`wasmvm` (`--tier 2`, warm `.twc`)** | `55,126.79` | — | — | **`55,126.79`** |
| `Bun 1.2.21` (JSC OMG) | `53,577.52` | `53,666.39` | `53,784.47` | `53,666.39` |
| `Node.js v24.10.0` (V8 TurboFan) | `51,452.36` | `51,267.71` | `51,645.62` | `51,452.36` |
| `Wasmtime 48.0.1` (Cranelift) | `50,775.48` | `50,738.01` | `50,892.94` | `50,775.48` |
| **`wasmvm` (`--tier 1 --no-cache`)** | `48,851.98` | — | — | `48,851.98` |
| `Deno 2.9.6` (V8 15.0) | `46,820.13` | — | — | `46,820.13` |

> **Note on Un-Niced Interactive Runs & Wave-5 Confirmation (`wasmvm@a2ecc28`)**: Under default interactive priority (`nice 0`), `wasmvm@57b6f67` reaches **56,094 iter/s** 5-run median (peak **56,898**). On the Wave-5 staged branch (`wasmvm@a2ecc28`, `perf/tier2-wasmi-sweep-and-cabi`), 3-run median CoreMark under `--nice 10` (`--wasi --tier 2 --no-cache`) improved **`+34.5%`** over the `7a8fe0d` branch baseline (`40,661.43 -> 54,685.56` iter/s, peak `54,865.58`, exact CRCs `seedcrc=0xe9f5`, `crclist=0xe714`, `crcmatrix=0x1fd7`, `crcstate=0x8e3a`) alongside the new embeddable `libwasmvm.a` (`2.37 MiB`, 14 `@ffi.export` C-ABI symbols). Both Wave-2 (`55,074` cold / `55,127` warm) and Wave-5 (`54,686` cold under `--nice 10`) consistently beat Bun JSC OMG, Node.js V8 TurboFan, Wasmtime Cranelift, and Deno V8 on the exact same machine.

## Key Engineering Highlights

1. **#1 CoreMark Throughput on Host**: `wasmvm --tier 2` beats **Bun JSC OMG by +2.6%–2.7%**, **Node.js V8 by +7.0%–7.1%**, **Wasmtime Cranelift by +8.5%–8.6%**, and **Deno V8 by +17.7%**, with 100% CoreMark CRC validation.
2. **Ultra-Compact Binary & Memory Footprint**:
   - Standalone CLI binary is **2.21 MiB** (`2,321,576 B`) — **20.9x smaller than Wasmtime** (`46.28 MiB`), **25.6x smaller than Bun** (`56.78 MiB`), and **50.6x smaller than Node.js** (`112.12 MiB`).
   - Warm-cache peak RSS is **3.25 MiB** (**8.0x less RAM than Wasmtime**, **13.2x less than Bun**, **15.4x less than Node.js**, **16.6x less than Deno**); cold Tier-1 JIT runs in **5.58 MiB** RSS with **30 ms** cold startup (**1.83x faster cold startup than Wasmtime's 55 ms**).
3. **Full WebAssembly 3.0 Compliance Including Tail Calls**: Official `wasm3/wasm-coremark` compiles with Lime1 + `-mtail-call`. While `Wasmer 7.3.0` rejects the official binary (`Validate("tail calls support is not enabled")` / `No backends support the required features`), `wasmvm` passes **82,374 / 82,374 (100%)** assertions across all 12 official Wasm 3.0 spec suites and runs official `coremark.wasm` out of the box.
4. **Formally Verified Runtime & Tier-2 JIT**: Verified by **18,792 Taut proofs**, A-08/A-09 universal lock-CFG & two-sided `-O0`/`-O2` effect-coloring audits, protocol model checking, and `0-sorry` Lean 4 proofs for Tier-2 JIT rewrites (`WasmInterpJitEquiv.lean`).

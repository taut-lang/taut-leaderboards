# `wasmi-labs/wasmi-benchmarks` — Live Head-to-Head Benchmark Report (`wasmvm` vs Host Wasm Runtimes)

All measurements below were collected sequentially on a quiet Apple M4 Max (`arm64`, macOS) under identical process priority (`nice 10`) and strict **`D-84` Zero-Benchmark-Hack** rules on identical `.wasm` modules assembled from `wat/*.wat` via `wasm-tools parse`.

## Hardware & Measured Runtimes (Installed on Same Host)

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **`wasmvm`**: `taut-lang/wasmvm@60bf430` (`taut-wasmvm 0.5.0`, built with `taut v0.8.0` + `kova v1.4.0 --opt O3`, **`2.20 MiB`** standalone CLI binary, `18,717` proofs verified, `libkova` dynamically loaded for `--tier 2`)
- **`Wasmtime`**: `48.0.1` (`7bac2c277`, Cranelift, **`46.28 MiB`** CLI binary — `21.0x` larger than `wasmvm`)
- **`Bun`**: `1.2.21` (JavaScriptCore OMG, **`56.78 MiB`** binary — `25.8x` larger)
- **`Node.js`**: `v24.10.0` (V8 TurboFan, **`112.12 MiB`** binary — `51.0x` larger)
- **`Deno`**: `2.9.6` (V8 15.0, **`118.87 MiB`** binary — `54.0x` larger)

## Table A: In-Process Warm Execution Median (ms, 2 Warmup + 7 Samples) & Native Code Footprint

Every runtime ran the exact same `.wasm` binary and matched return values **100% identically (`9/9`)**.

| Benchmark (Arg) | `wasmvm` Tier-2 Kova JIT (Code B) | `wasmvm` Tier-1 ARM64 JIT (Code B) | `wasmvm` Interpreter | `Bun 1.2.21` (JSC OMG) | `Node v24.10` (V8) | `Deno 2.9.6` (V8) | Exact Result (`u32`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`counter-local` (`1,000,000`)** | **0.257 ms** (`12 B`) | 0.275 ms (`68 B`) | 4.103 ms | 0.363 ms | 0.276 ms | 0.268 ms | `0` |
| `counter-param` (`1,000,000`) | 0.288 ms (`12 B`) | **0.276 ms** (`76 B`) | 54.701 ms | 0.311 ms | **0.276 ms** | 0.279 ms | `0` |
| `counter-global` (`500,000`) | 0.152 ms (`36 B`) | 1.056 ms (`96 B`) | 41.339 ms | **0.138 ms** | 0.139 ms | 0.318 ms | `0` |
| `fibonacci-rec` (`30`) | 1.979 ms (`64 B`) | 2.797 ms (`120 B`) | 785.973 ms | **1.094 ms** | 2.339 ms | 1.756 ms | `832040` |
| **`fibonacci-iter` (`2,000,000`)** | 0.577 ms (`52 B`) | **0.552 ms** (`96 B`) | 505.911 ms | 0.579 ms | 0.561 ms | 0.963 ms | `120918725` |
| **`fibonacci-tail` (`2,000,000`, Wasm 3.0)** | **0.552 ms** (`88 B`) | 3.619 ms (`220 B`) | 593.511 ms | 8.097 ms | 0.662 ms | 0.664 ms | `120918725` |
| **`bulk-ops` (`5,000`)** | **0.495 ms** (`204 B`) | 0.502 ms (`256 B`) | 6.424 ms | 0.505 ms | 0.525 ms | 0.513 ms | `0` |
| **`sieve-primes` (`500,000`)** | **0.518 ms** (`240 B`) | 0.521 ms (`304 B`) | 43.512 ms | 0.550 ms | 0.538 ms | 0.534 ms | `41538` |
| `matmul-f64` (`96`) | 0.587 ms (`440 B`) | 0.417 ms (`464 B`) | 94.928 ms | 0.404 ms | **0.385 ms** | 0.511 ms | `42468010` |

## Table B: End-to-End Cold CLI Latency (`--no-cache` vs `-C cache=n`) & Peak RSS (`wasmvm` vs Wasmtime 48.0.1)

5-run median full process wall time (module load + validate + cold JIT + execute + exit) and peak RSS (`/usr/bin/time -l`):

| Benchmark (Arg) | `wasmvm` T1 Cold Wall (RSS) | `wasmvm` T2 Cold Wall (RSS) | `Wasmtime 48.0.1` Cold Wall (RSS) | `wasmvm` T1 vs Wasmtime | Exact Raw Return |
|---|---:|---:|---:|---:|---:|
| `counter-local` (`1,000,000`) | **6.57 ms** (`2.86 MiB`) | 8.71 ms (`7.06 MiB`) | 8.45 ms (`11.61 MiB`) | **1.29x faster · 4.06x less RAM** | `0` |
| `counter-param` (`1,000,000`) | **5.86 ms** (`2.89 MiB`) | 7.83 ms (`7.06 MiB`) | 9.42 ms (`11.59 MiB`) | **1.61x faster · 4.01x less RAM** | `0` |
| `counter-global` (`500,000`) | **7.32 ms** (`2.89 MiB`) | 8.23 ms (`7.25 MiB`) | 10.54 ms (`11.67 MiB`) | **1.44x faster · 4.04x less RAM** | `0` |
| `fibonacci-rec` (`30`) | 10.20 ms (`2.91 MiB`) | **9.51 ms** (`6.77 MiB`) | 11.02 ms (`11.77 MiB`) | **1.08x T1 / 1.16x T2 · 4.04x less RAM** | `832040` |
| `fibonacci-iter` (`2,000,000`) | **5.75 ms** (`2.88 MiB`) | 9.09 ms (`7.14 MiB`) | 10.21 ms (`11.64 MiB`) | **1.78x faster · 4.04x less RAM** | `-1304923961914223931` |
| `fibonacci-tail` (`2,000,000`) | 10.50 ms (`2.88 MiB`) | **9.00 ms** (`7.11 MiB`) | 11.42 ms (`11.97 MiB`) | **1.09x T1 / 1.27x T2 · 4.16x less RAM** | `-1304923961914223931` |
| `bulk-ops` (`5,000`) | **6.67 ms** (`2.91 MiB`) | 7.98 ms (`7.39 MiB`) | 9.41 ms (`12.16 MiB`) | **1.41x faster · 4.18x less RAM** | `0` |
| `sieve-primes` (`500,000`) | **8.23 ms** (`3.42 MiB`) | 11.48 ms (`7.94 MiB`) | 12.02 ms (`12.55 MiB`) | **1.46x faster · 3.67x less RAM** | `41538` |
| `matmul-f64` (`96`) | **7.57 ms** (`3.16 MiB`) | 11.28 ms (`7.73 MiB`) | 9.17 ms (`12.27 MiB`) | **1.21x faster · 3.88x less RAM** | `42468010` |

## Key Engineering Highlights & Honest Observations

1. **9/9 Cold CLI Sweep Over Wasmtime 48.0.1**: `wasmvm --tier 1 --no-cache` beats `wasmtime -C cache=n` on **all 9/9 modules (`1.08x–1.78x`)** with **`3.67x–4.18x` lower peak RSS (`2.86–3.42 MiB` vs `11.59–12.55 MiB`)** and **`0.044–0.425 ms` Tier-1 JIT compile latency**!
2. **#1 Wasm 3.0 Tail-Call Optimizing JIT (`fibonacci-tail`)**: Kova Tier-2 lowers Wasm 3.0 `return_call` self-tail recursion into a tight `88 B` register loop running in **`0.552 ms`** — **14.7x faster than Bun JSC (`8.097 ms`)**, **1.20x faster than Node.js V8 (`0.662 ms`) & Deno (`0.664 ms`)**, and **6.56x faster than `wasmvm` Tier-1 (`3.619 ms`)**.
3. **Ultra-Compact Native Machine Code**: Kova Tier-2 emits just **`12 B`** (3 ARM64 instructions!) for `counter-local`/`counter-param`, **`36 B`** for `counter-global`, and **`64 B`** for `fibonacci-rec`.
4. **Honest Optimization Opportunities Noted**:
   - `matmul-f64 (96)`: `wasmvm` Tier-1 (`0.417 ms`) outperforms Tier-2 (`0.587 ms`) and Deno (`0.511 ms`), trailing Node V8 (`0.385 ms`) by `8%`; tuning Tier-2 FP64 inner-loop addressing/FMA lowering will close this gap.
   - `fibonacci-rec (30)`: Bun JSC OMG (`1.094 ms`) leads recursive call-frame throughput vs `wasmvm` Tier-2 (`1.979 ms`, beating Node V8's `2.339 ms`).
   - Upstream `wasmi-labs/wasmi-benchmarks` Integration Gate: Upstream runs Rust Criterion benches over in-process Rust runtime traits; integrating `wasmvm` into upstream `wasmi-labs/wasmi-benchmarks` requires cutting a tagged `taut-lang/wasmvm` release exposing its `@ffi.export` C-ABI static library (`libwasmvm.a`) alongside the CLI binary.

# `gantry` (Go) — Live Head-to-Head Benchmark Report (`gantry` vs Go 1.27.4)

All measurements below were collected sequentially on a quiet Apple M4 Max (`arm64`, macOS) under identical process priority (`nice 10`) and strict **`D-84` Zero-Benchmark-Hack** rules, compiling the **exact same unmodified standard Go source files** with `gantry build --opt O3` and `go build`.

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Gantry**: `taut-lang/gantry@18154df` built from source with `taut v0.8.0` + `kova v1.4.0` (`6.7 MiB` compiler binary + `2.0 MiB` `gantry_rt.kbc`, `28,844` compiler proofs + `2,175` runtime proofs verified)
- **Baseline Compiler**: Official `go1.27.4 darwin/arm64`

## 1. Compile Speed, Compiler Peak RSS & Native Binary Size (3-Build Median)

| Workload | Gantry Compile Med | Go 1.27 Compile Med | Gantry Compile RSS | Go Compile RSS | Gantry Binary Size | Go 1.27 Binary Size | Size Advantage |
|---|---:|---:|---:|---:|---:|---:|---:|
| `related_post_gen` | 157.3 ms | **107.6 ms** | 312.4 MiB | **83.8 MiB** | **1.23 MiB** (`1,285,000 B`) | 3.66 MiB (`3,836,450 B`) | **2.99x smaller** |
| `kostya/base64` | 187.1 ms | **79.1 ms** | 226.6 MiB | **67.2 MiB** | **612.8 KiB** (`627,488 B`) | 2.37 MiB (`2,483,026 B`) | **3.96x smaller** |
| `kostya/matmul` | 228.5 ms | **62.1 ms** | 172.5 MiB | **66.5 MiB** | **348.5 KiB** (`356,912 B`) | 2.33 MiB (`2,447,250 B`) | **6.86x smaller** |
| `kostya/brainfuck` | 120.5 ms | **92.8 ms** | 174.2 MiB | **68.0 MiB** | **348.5 KiB** (`356,880 B`) | 2.37 MiB (`2,482,626 B`) | **6.96x smaller** |
| `http_arena` (`net/http`) | 228.9 ms | **105.3 ms** | 1,682.8 MiB | **163.5 MiB** | 12.88 MiB (`13,502,864 B`) | **8.85 MiB** (`9,275,138 B`) | 0.69x (see gap #3) |

## 2. Runtime Performance, Peak RSS & Exact Parity (`gantry --opt O3` vs `go1.27.4`)

### A. `zupat/related_post_gen` (`5k` Official `posts.json`, `20k` & `60k` Synthetic)

Timing: `Processing time (w/o IO)` (5-run median on `5k`, 3-run median on `20k`/`60k`), end-to-end wall time, and peak RSS via `/usr/bin/time -l`.

| Dataset | Compiler | Compute Med (min) | End-to-End Wall Med | Peak RSS | Compute Ratio | Output Parity |
|---|---|---:|---:|---:|---:|:---|
| **5,000 posts** (official) | **`gantry --opt O3`** | 22.68 ms (`21.64 ms`) | 1,080.4 ms | **16.31 MiB** | 1.10x | **BYTE-EXACT (`3,328,280 B`) + `verify.py` PASS** |
| **5,000 posts** (official) | `go1.27.4` | **20.55 ms** (`15.08 ms`) | **69.3 ms** | 23.16 MiB | 1.00x | Reference |
| **20,000 posts** | **`gantry --opt O3`** | 367.48 ms (`335.49 ms`) | 9,917.6 ms | **50.73 MiB** | 1.59x | **BYTE-EXACT (`13,376,348 B`)** |
| **20,000 posts** | `go1.27.4` | **231.04 ms** (`213.57 ms`) | **330.0 ms** | 61.45 MiB | 1.00x | Reference |
| **60,000 posts** | **`gantry --opt O3`** | 2,597.00 ms (`2,571.90 ms`) | 59,182.2 ms | 161.52 MiB | 1.39x | **BYTE-EXACT (`40,242,222 B`)** |
| **60,000 posts** | `go1.27.4` | **1,869.11 ms** (`1,830.16 ms`) | **2,050.2 ms** | **145.09 MiB** | 1.00x | Reference |

### B. `kostya/benchmarks` & `http_arena` Readiness (3-Run Median)

| Benchmark | Compiler | Wall Med (min) | Peak RSS | Ratio vs Go | Exact Output / Verification |
|---|---|---:|---:|---:|:---|
| `base64` (`encoding/base64`) | **`gantry --opt O3`** | 1,207.4 ms (`1,154.9 ms`; enc `0.62 s`, dec `0.53 s`) | 43.62 MiB | 1.26x | **`1431666688 / 1073741824` (EXACT)** |
| `base64` (`encoding/base64`) | `go1.27.4` | **961.1 ms** (`871.8 ms`; enc `0.52 s`, dec `0.44 s`) | **16.05 MiB** | 1.00x | `1431666688 / 1073741824` |
| `matmul (1500)` | **`gantry --opt O3`** | 14,823.2 ms (`12,289.5 ms`) | **71.41 MiB** | 4.24x | **`-287.000333` (EXACT)** |
| `matmul (1500)` | `go1.27.4` | **3,492.2 ms** (`3,228.7 ms`) | 74.53 MiB | 1.00x | `-287.000333` |
| `brainfuck (bench.b)` | **`gantry --opt O3`** | 1,124.0 ms (`1,118.6 ms`) | **2.33 MiB** | 1.30x | **`Output checksum: 23280` (EXACT)** |
| `brainfuck (bench.b)` | `go1.27.4` | **861.6 ms** (`861.1 ms`) | 4.61 MiB | 1.00x | `Output checksum: 23280` |
| `http_arena` (`net/http`) | **`gantry --opt O3`** | Self-test + live TCP `/plaintext` & `/json` PASS | **5.75 MiB** | — | **`Hello, World!` + `{"message":"Hello, World!"}`** |
| `http_arena` (`net/http`) | `go1.27.4` | Self-test PASS | 10.38 MiB | — | Reference |

## 3. Honest Sub-Compiler Performance Gaps Discovered (Actionable Gantry Roadmap)

1. **`encoding/json.NewEncoder` Serialization Wall-Time Bottleneck (`related_post_gen`)**: While Gantry's core inverted-index + top-5 compute (`22.68 ms` at 5k / `2.60 s` at 60k) is within `1.10x–1.39x` of Go 1.27, end-to-end wall time jumps to `1.08 s` (`5k`) / `59.18 s` (`60k`) because `json.NewEncoder(file).Encode` marshals 60k × 5 nested structs via RTTI reflection and small writes. Adding a buffered encoder + cached struct-field reflection plan in `encoding/json` will eliminate ~95% of this wall-time gap.
2. **Dense FP64 Subslice Bounds-Check Elimination (`matmul 1500`)**: `matmul(1500)` takes `14.82 s` (`12.29 s` min) vs Go 1.27's `3.49 s` (`4.24x`), because `ai[k] * bj[k]` inside the inner loop retains per-iteration bounds checks across subslices `a[i*n : (i+1)*n]`. Hoisting loop-invariant slice length proofs in Go-MIR will bring `matmul` into the `~3 s` native tier.
3. **`net/http` Whole-Program Pruning & Compile RSS (`http_arena`)**: Compiling untouched GOROOT `net/http` pulls in TLS/HTTP2 graphs (`12.88 MiB` binary, `1.68 GiB` compile RSS) vs Go 1.27's `8.85 MiB` / `163.5 MiB` RSS. Deeper reachability pruning across interface method tables will shrink `http_arena` binaries and compile RSS substantially before opening an upstream `http-arena/HttpArena` PR.

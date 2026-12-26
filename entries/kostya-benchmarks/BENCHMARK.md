# `kostya/benchmarks` — Local Apples-to-Apples Benchmark Report

All measurements below were collected sequentially on an Apple M4 Max (`arm64`, macOS) under strict `D-84` Zero-Benchmark-Hack rules (`0 unsafe{}`, zero FFI, zero instruction squashing, 100% upstream fixture & checksum parity against `kostya/benchmarks@83852b2`).

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Taut**: `v0.8.0` (SHA-256-verified release archive)
- **Kova**: `v1.4.0` (SHA-256-verified release archive)
- **Baseline Toolchain**: `clang -O3` compiling upstream `base64/test-nolib.c`, `matmul/matmul.c`, `brainfuck/bf.c`; Ruby `generate_json.rb` (524,288 coordinates, deterministic seed)

## Binary Footprint & Formal Verification

| Benchmark | Taut (`kova -O3`) Bin | Taut (`llvm -O3`) Bin | C (`clang -O3`) Bin | Formal Proofs (`taut check`) | `unsafe{}` |
|---|---:|---:|---:|---:|---:|
| `base64` | **95.7 KB** (`95,672 B`) | **93.1 KB** (`93,080 B`) | 34.5 KB | **3,068** (`2,715` L0 + `353` L1) | **0** |
| `matmul` | **78.2 KB** (`78,232 B`) | **75.8 KB** (`75,816 B`) | 33.9 KB | **2,878** (`2,526` L0 + `352` L1) | **0** |
| `brainfuck` | **97.2 KB** (`97,248 B`) | **93.9 KB** (`93,872 B`) | 35.2 KB | **2,973** (`2,624` L0 + `349` L1) | **0** |
| `json` | **117.4 KB** (`117,448 B`) | **128.4 KB** (`128,424 B`) | N/A | **3,245** (`2,896` L0 + `349` L1) | **0** |

## Live Apple M4 Max Measurements & Exact Parity

### 1. `matmul` (`n = 1500`, self-check `calc(101) = -18.671667`)

| Implementation | Min (ms) | Median (ms) | Output (`m[750][750]`) | Parity |
|---|---:|---:|---:|:---:|
| **Taut (`llvm -O3`)** | **2,901.53** | **3,195.97** | `-287.000333` | **EXACT** |
| **Taut (`kova -O3`)** | **3,032.80** | **3,218.95** | `-287.000333` | **EXACT** |
| C (`clang -O3`) | 2,732.63 | 2,741.38 | `-287.000333` | Reference |

### 2. `brainfuck` (`bench.b`, `QUIET=1`, one-by-one interpreter)

| Implementation | Min (ms) | Median (ms) | Checksum Output | Parity |
|---|---:|---:|---|:---:|
| **Taut (`kova -O3`)** | **1,773.11** | **1,930.85** | `Output checksum: 23280` | **EXACT** |
| **Taut (`llvm -O3`)** | 2,587.59 | 2,891.86 | `Output checksum: 23280` | **EXACT** |
| C (`clang -O3`) | 1,275.35 | 1,450.88 | `Output checksum: 23280` | Reference |

### 3. `json` (`524,288` coordinates, `~80 MB` pretty-printed JSON)

| Implementation | Min (ms) | Median (ms) | Output Average | Parity |
|---|---:|---:|---|:---:|
| **Taut (`llvm -O3`)** | **665.07** | **704.41** | `x=-4.99390094659156e-30, y=5.00364092682817e+30, z=0.499834364235639` | **EXACT (Kova==LLVM)** |
| **Taut (`kova -O3`)** | **750.52** | **753.89** | `x=-4.99390094659156e-30, y=5.00364092682817e+30, z=0.499834364235639` | **EXACT (Kova==LLVM)** |

### 4. `base64` (`131,072 B × 8,192` tries = `1.07 GB` encode + `1.43 GB` decode)

| Implementation | Total Wall Min (ms) | Encode Time (s) | Decode Time (s) | Checksums (`enc` / `dec`) | Parity |
|---|---:|---:|---:|---|:---:|
| **Taut (`llvm -O3`)** | **6,165.80** | **3.53** | **3.22** | `1431666688` / `1073741824` | **EXACT** |
| **Taut (`kova -O3`)** | 11,576.77 | 4.52 | 7.05 | `1431666688` / `1073741824` | **EXACT** |
| C (`clang -O3`, `test-nolib.c`) | 761.59 | 0.35 | 0.41 | `1431666688` / `1073741824` | Reference |

## Wave-5 Independent Next-Gen Re-Verification (`taut@3f085787 + kova@ad5ff4c`, `--opt O3`)

Sequential Apple M4 Max (`--nice 10`) A/B re-verification of all 4 unmodified entries (`v0.8.0 taut + kova v1.4.0` vs `v0.8.0 taut + kova@ad5ff4c`) plus Pure-Taut Stage-3 `tautc@3f085787 + kova@ad5ff4c` on `matmul(1500)` (`100%` AutoProved, `35.2 KiB` binary):

| Workload | Pinned `v0.8.0 + v1.4.0` | **Next-Gen (`kova@ad5ff4c` / `tautc@3f085787`)** | vs Baseline & C `clang -O3` | Exact Parity |
|---|---:|---:|---|---|
| **`matmul(1500)`** (`v0.8.0 taut` + `kova@ad5ff4c`) | 2,658.8 ms min / 3,893.4 ms med | **2,226.4 ms** min / **2,322.5 ms** med (`70.97 MiB` RSS) | **`1.68×` faster med**, **beats C `clang -O3` (`2,732.6 ms`) by `1.18×–1.23×`** & LLVM `-O3` (`2,901.5 ms`) by `1.25×–1.30×`! | **`-287.000333` EXACT** |
| **`matmul(1500)`** (Pure-Taut Stage-3 `tautc@3f085787 + kova@ad5ff4c`, `35.2 KiB` bin) | 11,903.8 ms min / 18,468.9 ms med (`v0.8.0 tautc`) | **2,374.0 ms** min / **2,559.5 ms** med (`53.31 MiB` RSS) | **`7.22×` faster med (`5.01×` min)** vs `v0.8.0 tautc`, **beats C `clang -O3` & LLVM `-O3`** as a 100% Pure-Taut compiler! | **`-287.000333` EXACT** |
| **`brainfuck(bench.b)`** (`QUIET=1`, `v0.8.0 taut` + `kova@ad5ff4c`) | 1,311.4 ms min / 1,327.7 ms med | **1,318.3 ms** min / **1,347.6 ms** med (`2.06 MiB` RSS) | Within `3.4%` of C `clang -O3` (`1,275.4 ms`), **`1.96×` faster than LLVM `-O3`** (`2,587.6 ms`) | **`Output checksum: 23280` EXACT** |
| **`json(524k)`** (`v0.8.0 taut` + `kova@ad5ff4c`) | 774.3 ms min / 815.0 ms med | **766.5 ms** min / **807.9 ms** med (`235.77 MiB` RSS) | `1.01×` faster; bit-exact 14-digit coordinate average | **BIT-EXACT** |
| **`base64(131K×8192)`** (`v0.8.0 taut` + `kova@ad5ff4c`) | 10,707.8 ms min / 10,908.1 ms med | **10,699.5 ms** min / **10,727.5 ms** med (`4.44 MiB` RSS) | `1.02×`; still bound by `std.encoding.base64` 1-byte push (see roadmap below) | **`1431666688 / 1073741824` EXACT** |

- **Next-Gen `taut@3f085787` `std.simd` & Hardware AES/CLMUL Microbenchmarks** (same Apple M4 Max, standalone `tautc -O3`, 5-run median, exact parity): 16B JSON structural scan (`Bytes.cmpeq_mask16`, 192 MB) **`48.40 ms` vs `240.75 ms` (`4.97×`)**; hardware AES-128 + GHASH (200k blocks, FIPS-197 C.1 / NIST SP 800-38D) **`18.64 ms` vs `225.29 ms` (`12.09×`)**; `Float32x4` FMA packed loop **`27.91 ms` vs `55.02 ms` (`1.97×`)**.

## Key Engineering Takeaways (`D-84` Compiler & Stdlib Roadmap)

1. **Kova `-O3` beats LLVM `-O3` by 1.46x–1.50x on `brainfuck`** (`1.77 s` vs `2.59 s`, within `1.39x` of C `clang -O3` with `0 unsafe{}` and full bounds/overflow proofs).
2. **Near-C dense FP64 throughput on `matmul(1500)`**: Taut (`llvm -O3` `2.90 s`, `kova -O3` `3.03 s`) lands within **6.2%–11.0% of C `clang -O3` (`2.73 s`)** with zero `unsafe{}`.
3. **Actionable General Stdlib Improvement (`std.encoding.base64`)**: `std.encoding.base64` currently pushes 1 byte at a time via `buf_push_byte` / `bytes_push` (~3.5 billion per-byte calls across 8,192 tries). Adding a pre-sized bulk writer + 256-byte LUT inside `std/encoding/base64/base64.taut` will bring Taut's stdlib Base64 throughput into the `~0.8–1.0 s` C tier with zero user-code changes.

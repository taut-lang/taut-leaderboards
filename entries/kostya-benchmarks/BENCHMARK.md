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

## Key Engineering Takeaways (`D-84` Compiler & Stdlib Roadmap)

1. **Kova `-O3` beats LLVM `-O3` by 1.46x–1.50x on `brainfuck`** (`1.77 s` vs `2.59 s`, within `1.39x` of C `clang -O3` with `0 unsafe{}` and full bounds/overflow proofs).
2. **Near-C dense FP64 throughput on `matmul(1500)`**: Taut (`llvm -O3` `2.90 s`, `kova -O3` `3.03 s`) lands within **6.2%–11.0% of C `clang -O3` (`2.73 s`)** with zero `unsafe{}`.
3. **Actionable General Stdlib Improvement (`std.encoding.base64`)**: `std.encoding.base64` currently pushes 1 byte at a time via `buf_push_byte` / `bytes_push` (~3.5 billion per-byte calls across 8,192 tries). Adding a pre-sized bulk writer + 256-byte LUT inside `std/encoding/base64/base64.taut` will bring Taut's stdlib Base64 throughput into the `~0.8–1.0 s` C tier with zero user-code changes.

# `hanabi1224/Programming-Language-Benchmarks` — Local Apples-to-Apples Benchmark Report

All measurements below were collected sequentially on an Apple M4 Max (`arm64`, macOS) under strict `D-84` Zero-Benchmark-Hack rules (`0 unsafe{}`, zero FFI, strict IEEE-754 floating-point semantics, exact byte-for-byte match against all 10 upstream `_out` test fixtures from `hanabi1224/Programming-Language-Benchmarks@ad18b20`).

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Taut**: `v0.8.0` (SHA-256-verified release archive)
- **Kova**: `v1.4.0` (SHA-256-verified release archive)
- **Baseline Toolchain**: `go1.27` compiling upstream `1.go` entries directly

## Binary Footprint & Formal Verification

| Problem | Taut (`kova -O3`) Bin | Taut (`llvm -O3`) Bin | Go 1.27 Bin | Size Advantage vs Go | Formal Proofs (`taut check`) | `unsafe{}` |
|---|---:|---:|---:|---:|---:|---:|
| `spectral-norm` | **73.1 KB** (`73,072 B`) | **54.4 KB** (`54,432 B`) | 2,553.0 KB | **34.9x–46.9x smaller** | **2,609** (`2,290` L0 + `319` L1) | **0** |
| `nbody` | **73.2 KB** (`73,208 B`) | **71.2 KB** (`71,176 B`) | 2,553.4 KB | **34.9x–35.9x smaller** | **2,551** (`2,232` L0 + `319` L1) | **0** |
| `binarytrees` | **72.2 KB** (`72,160 B`) | **71.4 KB** (`71,360 B`) | 2,430.4 KB | **33.7x–34.1x smaller** | **2,552** (`2,233` L0 + `319` L1) | **0** |
| `mandelbrot` | **73.9 KB** (`73,856 B`) | **71.6 KB** (`71,552 B`) | 2,735.0 KB | **37.0x–38.2x smaller** | **2,636** (`2,317` L0 + `319` L1) | **0** |

## Official Upstream Benchmark Input Timings (3 Runs Each, Wall Time)

### 1. `spectral-norm` (`n = 2000`, `n = 4000`)

| Input | Implementation | Min (ms) | Median (ms) | Output | Exact Match |
|---|---|---:|---:|---|:---:|
| `2000` | **Taut (`kova -O3`)** | **117.10** | **117.16** | `1.274224152` | PASS |
| `2000` | **Taut (`llvm -O3`)** | 119.18 | 119.57 | `1.274224152` | PASS |
| `2000` | Go 1.27 (`1.go`) | 103.21 | 104.38 | `1.274224152` | PASS |
| `4000` | **Taut (`kova -O3`)** | **458.45** | **460.33** | `1.274224153` | PASS |
| `4000` | **Taut (`llvm -O3`)** | 486.04 | 552.88 | `1.274224153` | PASS |
| `4000` | Go 1.27 (`1.go`) | 560.47 | 634.42 | `1.274224153` | PASS |

### 2. `nbody` (`n = 500000`, `n = 5000000`)

| Input | Implementation | Min (ms) | Median (ms) | Final Energy | Exact Match |
|---|---|---:|---:|---|:---:|
| `500000` | **Taut (`llvm -O3`)** | **61.41** | **63.78** | `-0.169096567` | PASS |
| `500000` | **Taut (`kova -O3`)** | 76.79 | 77.61 | `-0.169096567` | PASS |
| `500000` | Go 1.27 (`1.go`) | 41.10 | 43.83 | `-0.169096567` | PASS |
| `5000000` | **Taut (`llvm -O3`)** | **611.65** | **640.20** | `-0.169083134` | PASS |
| `5000000` | **Taut (`kova -O3`)** | 684.67 | 692.10 | `-0.169083134` | PASS |
| `5000000` | Go 1.27 (`1.go`) | 360.95 | 372.23 | `-0.169083134` | PASS |

### 3. `binarytrees` (`n = 15`, `n = 18`)

| Input | Implementation | Min (ms) | Median (ms) | Long-Lived Check | Exact Match |
|---|---|---:|---:|---|:---:|
| `15` | **Taut (`kova -O3`)** | **44.94** | **50.90** | `65535` | PASS |
| `15` | **Taut (`llvm -O3`)** | 58.52 | 63.42 | `65535` | PASS |
| `15` | Go 1.27 (`1.go`) | 138.34 | 192.88 | `65535` | PASS |
| `18` | **Taut (`kova -O3`)** | **475.18** | **478.03** | `524287` | PASS |
| `18` | **Taut (`llvm -O3`)** | 701.27 | 844.94 | `524287` | PASS |
| `18` | Go 1.27 (`1.go`) | 1,352.52 | 1,382.94 | `524287` | PASS |

### 4. `mandelbrot` (`n = 1000`, `n = 5000`)

| Input | Implementation | Min (ms) | Median (ms) | MD5 Digest | Upstream IEEE-754 Parity |
|---|---|---:|---:|---|:---:|
| `1000` | **Taut (`llvm -O3`)** | **51.65** | **51.75** | `b21351ceb0292c4e755e911918e40cd9` | **Strict IEEE-754 (`1`/`200`/`500` exact)** |
| `1000` | **Taut (`kova -O3`)** | **57.60** | **59.67** | `b21351ceb0292c4e755e911918e40cd9` | **Strict IEEE-754 (`1`/`200`/`500` exact)** |
| `1000` | Go 1.27 (`1.go`) | 98.72 | 100.65 | `be7459524850b328dfd7bc0b68bda29f` | ARM64 FMA drift (fails `200_out`/`500_out`) |
| `5000` | **Taut (`llvm -O3`)** | **1,364.83** | 1,839.25 | `6d36f1f6378f34eb52f92d118912b22f` | **Strict IEEE-754 (`1`/`200`/`500` exact)** |
| `5000` | **Taut (`kova -O3`)** | **1,440.14** | **1,524.83** | `6d36f1f6378f34eb52f92d118912b22f` | **Strict IEEE-754 (`1`/`200`/`500` exact)** |
| `5000` | Go 1.27 (`1.go`) | 2,546.85 | 2,714.61 | `acb9c02f7b04e9c648e774c3ed806945` | ARM64 FMA drift (fails `200_out`/`500_out`) |

## Wave-5 Independent Next-Gen Re-Verification (`v0.8.0 taut + kova@ad5ff4c`, `--opt O3`)

Sequential Apple M4 Max (`--nice 10`) A/B re-verification of all 4 unmodified entries (`v0.8.0 + kova v1.4.0` vs `v0.8.0 + kova@ad5ff4c`, 3 runs each, 100% byte-exact parity):

| Problem (Input) | Pinned `v0.8.0 + v1.4.0` | **Next-Gen `v0.8.0 + kova@ad5ff4c`** | vs Go 1.27 (`1.go`) | Exact Output / MD5 |
|---|---:|---:|---|---|
| **`binarytrees(18)`** | 457.8 ms min / 470.2 ms med | **441.0 ms** min / **462.3 ms** med (`17.95 MiB` RSS) | **`3.07×` faster than Go 1.27** (`1,352.5 ms`), `0` GC pauses | `524287` **EXACT** |
| **`mandelbrot(5000)`** | **992.4 ms** min / 1,037.1 ms med | **1,018.5 ms** min / **1,038.8 ms** med (`25.84 MiB` RSS) | **`2.50×–2.57×` faster than Go 1.27** (`2,546.9 ms`), strict IEEE-754 | `6d36f1f6378f34eb52f92d118912b22f` **EXACT** |
| **`spectral-norm(4000)`** | **488.9 ms** min / 498.0 ms med | 514.8 ms min / 531.7 ms med (`1.94 MiB` RSS) | **`1.09×–1.19×` faster than Go 1.27** (`560.5 ms` min / `634.4 ms` med) | `1.274224153` **EXACT** |
| **`nbody(5000000)`** | **754.4 ms** min / 755.9 ms med | 814.9 ms min / 863.9 ms med (`1.84 MiB` RSS) | Honest regression check: `kova@ad5ff4c` +8% on scalar `nbody` (`754 -> 815 ms`) vs `v1.4.0`; tracked for next Kova tune | `-0.169083134` **EXACT** |

## Key Engineering Findings

1. **Perceus RC crushes GC on `binarytrees`**: Taut `kova -O3` finishes `binarytrees(18)` in **475.2 ms** (**2.85x faster than Go 1.27** and **1.48x–1.77x faster than LLVM `-O3`**) with zero GC pauses and deterministic `live=0` deallocation.
2. **Kova `-O3` beats both LLVM `-O3` and Go 1.27 on `spectral-norm(4000)`**: `458.5 ms` vs LLVM `486.0 ms` and Go `560.5 ms` min / `634.4 ms` med.
3. **Strict IEEE-754 determinism on ARM64**: Both Taut Kova and Taut LLVM match all 3 upstream `mandelbrot` MD5 golden outputs (`1_out`, `200_out`, `500_out`) byte-for-byte while beating Go 1.27 by **1.77x–1.91x**, whereas Go 1.27's ARM64 FMA contraction drifts on `200_out` (`dcd13031...` != `b824dffc...`) and `500_out` (`c350d893...` != `15c00e9a...`).

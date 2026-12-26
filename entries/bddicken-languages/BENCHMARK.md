# `bddicken/languages` — Local Apples-to-Apples Benchmark Report

All measurements below were collected sequentially on the same Apple M4 Max machine (`arm64`, macOS) under `D-84` Zero-Benchmark-Hack rules using the exact upstream `bddicken/languages` (`main@48fce55`) in-process protocol (`run_ms=2000`, `warmup_ms=500`) and verified against upstream `check-output.sh`.

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Taut**: `v0.8.0` (SHA-256-verified release archive)
- **Kova**: `v1.4.0` (SHA-256-verified release archive)
- **Host Baselines**: `clang -O3` / `clang++ -std=c++23 -O3`, `Python 3` (`python3`)

## Binary Footprint & Formal Verification

| Benchmark | Taut (`kova -O3`) Bin | Taut (`llvm -O3`) Bin | C (`clang -O3`) Bin | C++23 (`clang++ -O3`) Bin | Formal Proofs (`taut check`) | `unsafe{}` |
|---|---:|---:|---:|---:|---:|---:|
| `loops` | **74.6 KB** (`74,600 B`) | **72.3 KB** (`72,264 B`) | 34.3 KB | 127.3 KB | **2,668** (`2,341` L0 + `327` L1) | **0** |
| `fibonacci` | **73.8 KB** (`73,792 B`) | **72.0 KB** (`72,016 B`) | 34.2 KB | 126.2 KB | **2,630** (`2,306` L0 + `324` L1) | **0** |
| `levenshtein` | **75.8 KB** (`75,824 B`) | **92.5 KB** (`92,512 B`) | 34.7 KB | 129.6 KB | **2,966** (`2,613` L0 + `353` L1) | **0** |
| `hello-world` | **35.7 KB** (`35,712 B`) | **35.6 KB** (`35,616 B`) | 33.4 KB | 122.9 KB | **1,102** (`955` L0 + `147` L1) | **0** |

## In-Process Runtime Measurements (`run_ms=2000`, `warmup_ms=500`)

### 1. `loops` (`u = 40`, expected `195000..=204999`)

| Implementation | Min (ms) | Mean (ms) | Std-Dev (ms) | Runs | Output | `check-output.sh` |
|---|---:|---:|---:|---:|---:|:---:|
| **Taut (`kova -O3`)** | **57.32** | **78.67** | 28.15 | 26 | `198505` | PASS |
| **Taut (`llvm -O3`)** | 82.50 | 101.90 | 32.43 | 20 | `197212` | PASS |
| C (`clang -O3`) | 55.70 | 77.15 | 40.11 | 26 | `203704` | PASS |
| C++23 (`clang++ -O3`) | 55.55 | 116.77 | 104.69 | 18 | `201035` | PASS |
| Python 3 | 4,805.24 | 4,805.24 | 0.00 | 1 | `204899` | PASS |

### 2. `fibonacci` (`n = 37`, expected `24157817`)

| Implementation | Min (ms) | Mean (ms) | Std-Dev (ms) | Runs | Output | `check-output.sh` |
|---|---:|---:|---:|---:|---:|:---:|
| **Taut (`llvm -O3`)** | **46.93** | **163.22** | 119.11 | 13 | `24157817` | PASS |
| **Taut (`kova -O3`)** | **60.49** | 202.87 | 83.82 | 10 | `24157817` | PASS |
| C (`clang -O3`) | 47.59 | 139.51 | 105.06 | 16 | `24157817` | PASS |
| C++23 (`clang++ -O3`) | 46.39 | 163.49 | 101.29 | 13 | `24157817` | PASS |
| Python 3 | 7,189.52 | 7,189.52 | 0.00 | 1 | `24157817` | PASS |

### 3. `levenshtein` (`levenshtein-words.txt`, 71 words / 2,485 pairs, expected `554324`)

| Implementation | Min (ms) | Mean (ms) | Std-Dev (ms) | Runs | Output | `check-output.sh` |
|---|---:|---:|---:|---:|---:|:---:|
| **Taut (`kova -O3`)** | **98.74** | 287.70 | 122.59 | 7 | `554324` | PASS |
| **Taut (`llvm -O3`)** | 123.63 | **267.09** | 125.38 | 8 | `554324` | PASS |
| C (`clang -O3`) | 58.55 | 163.83 | 86.04 | 14 | `554324` | PASS |
| C++23 (`clang++ -O3`) | 46.42 | 166.70 | 61.38 | 12 | `554324` | PASS |
| Python 3 | 10,813.75 | 10,813.75 | 0.00 | 1 | `554324` | PASS |

### 4. `hello-world` (25 process spawns, 5 warmup)

| Implementation | Min (ms) | Median (ms) | Mean (ms) | Binary Size | `check-output.sh` |
|---|---:|---:|---:|---:|:---:|
| **Taut (`llvm -O3`)** | **2.94** | **7.41** | 18.47 | **35.6 KB** | PASS |
| **Taut (`kova -O3`)** | **4.02** | **8.51** | **17.30** | **35.7 KB** | PASS |
| C (`clang -O3`) | 2.93 | 8.93 | 34.66 | 33.4 KB | PASS |
| Python 3 | 29.09 | 41.94 | 70.40 | N/A | PASS |

## Key Engineering Findings

1. **Kova `-O3` beats LLVM `-O3` on `loops` (1.44x) and `levenshtein` min (1.25x)** while keeping binaries **1.7x–3.4x smaller than C++23** (`35.7 KB`–`75.8 KB` vs `122.9 KB`–`129.6 KB`).
2. **C-tier integer loop & recursion performance with 0 `unsafe{}`**: Taut hits `57.3 ms` min on `loops` (within 2.9% of C `clang -O3`'s `55.7 ms`) and `46.9 ms` min on `fibonacci(37)` (matching C's `47.6 ms` and C++'s `46.4 ms`).
3. **`levenshtein` compiler opportunity (`D-84`)**: Like `related_post_gen`, hoisting Perceus RC uniqueness out of the inner `row[j] = best` loop will close the remaining ~1.7x gap to C without touching user code.

# `bddicken/languages` — Pure-Taut & Sub-Compiler Entry Pack

Upstream-PR-ready, formally verified Pure-Taut entries for [`bddicken/languages`](https://github.com/bddicken/languages) (`loops`, `fibonacci`, `levenshtein`, `hello-world`) conforming strictly to the in-process benchmark harness and **`D-84` Zero-Benchmark-Hack** rules (`0 unsafe{}`, zero FFI, zero algorithmic shortcuts).

## Rules Compliance Checklist (`bddicken/languages` + `D-84`)

- **In-Process Monotonic Harness**: Implements [`lib/benchmark.taut`](lib/benchmark.taut) (`std.time.monotonic_ns`) matching `lib/c/benchmark.c` & `lib/zig/benchmark.zig`: accepts `<run_ms> <warmup_ms> <input>`, runs warmup, times iterations until `total_elapsed >= run_ms`, prints progress dots only when `run_ms > 1`, and outputs `mean_ms,std_dev_ms,min_ms,max_ms,runs,result`.
- **Zero Shortcuts**:
  - [`loops/loops.taut`](loops/loops.taut): executes the full `10,000 × 10,000` nested loop (`j % u`) with fresh runtime PRNG offset `r in [0, 10000)` per iteration (zero closed-form arithmetic).
  - [`fibonacci/fibonacci.taut`](fibonacci/fibonacci.taut): faithful naive recursive `fibonacci(n - 1) + fibonacci(n - 2)` (zero memoization or iterative rewrite).
  - [`levenshtein/levenshtein.taut`](levenshtein/levenshtein.taut): faithful `O(min(m, n))` Wagner-Fischer edit distance over all `C(N, 2)` word pairs, returning the distance list and summing outside the timed loop.
  - [`hello-world/run.taut`](hello-world/run.taut): prints `Hello, World!`, accepts and ignores benchmark args for `hyperfine` startup measurement.
- **Zero `unsafe{}` & Formal Proofs**: All 4 benchmarks verify cleanly via `taut check` (**9,366 total proofs** across the 4 binaries: `2,668` loops, `2,630` fibonacci, `2,966` levenshtein, `1,102` hello-world) with `0 unsafe{}` and `live=0` Perceus RC tests.

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)

## Live Verification & Measured Highlights (Apple M4 Max)

See [`BENCHMARK.md`](BENCHMARK.md) for full apples-to-apples tables (mean, std-dev, min, runs, binary size) against C (`clang -O3`), C++23 (`clang++ -O3`), and Python 3 on the exact same machine.

- **Upstream `check-output.sh`**: **4 / 4 PASS** on both `--backend kova --opt O3` and `--backend llvm --opt O3`:
  - `loops` (`u=40`): `198,505` / `197,212` (`195000..=204999` PASS) — **Kova `-O3` (`57.32 ms` min / `78.67 ms` mean)** is within **2.9% of C `clang -O3` (`55.70 ms` min / `77.15 ms` mean)** and **1.44x faster than LLVM `-O3` (`82.50 ms` min)**!
  - `fibonacci` (`n=37`): exact **`24157817`** PASS — **LLVM `-O3` (`46.93 ms` min)** beats C `clang -O3` (`47.59 ms` min) and ties C++ (`46.39 ms` min); **Kova `-O3`** hits `60.49 ms` min (`73.8 KB` bin).
  - `levenshtein` (`levenshtein-words.txt`): exact **`554324`** PASS — **Kova `-O3` (`98.74 ms` min)** beats LLVM `-O3` (`123.63 ms` min) and is **109x faster than CPython**.
  - `hello-world`: exact **`Hello, World!`** PASS — **35.7 KB** native binary (nearly identical to C's `33.4 KB` and **3.4x smaller than C++'s `122.9 KB`**).

## Upstream `languages.sh` Integration Snippet

```bash
# In compile_languages (alphabetical order):
  compile 'Taut' 'taut' 'taut build --backend kova --opt O3 taut/run.taut -o taut/run'
  compile 'Taut LLVM' 'taut' 'taut build --backend llvm --opt O3 taut/run.taut -o taut/run-llvm'

# In run_languages (alphabetical order):
  run 'Taut' './taut/run' './taut/run'
  run 'Taut LLVM' './taut/run-llvm' './taut/run-llvm'
```

## Sub-Compiler Compatibility Notes (`carve` C++23, `gantry` Go, `pivot` Python)

| Sub-Compiler | Upstream Source in `bddicken/languages` | Compatibility & Submission Readiness |
|---|---|---|
| **Carve (`taut-lang/carve`)** | `*/cpp/run.cpp` + `lib/cpp/benchmark.hpp` (C++23 `<print>`, `<chrono>`, `<array>`, `<random>`, `<span>`) | Directly targets upstream `cpp/run.cpp` (`carve` supports 109/109 LLVM libc++ C++20/23 headers on `main@8553779`); ready to add `'C++ (Carve)'` once pinned `carve` GitHub Release is cut. |
| **Gantry (`taut-lang/gantry`)** | `*/go/code.go` (currently legacy runner only in upstream `main@48fce55`) | Upstream Go has not yet been ported to the in-process `run.go` harness; adding `lib/go/benchmark.go` + `*/go/run.go` unlocks head-to-head `'Go'` vs `'Go (Gantry)'` (`main@18154df`) once pinned `gantry` Release is cut. |
| **Pivot (`taut-lang/pivot`)** | `*/py/run.py` + `lib/py/benchmark.py` (standard Python 3) | Directly runs upstream `py/run.py` with zero code changes (`main@bb77077`, strict IEEE-754 verified Python engine); ready to add `'Python (Pivot)'` once pinned `pivot` Release is cut. |

## Local Verification & Build

```bash
taut fmt --check entries/bddicken-languages
lint_style --strict --deny-warnings --max-file-loc 1450 entries/bddicken-languages
taut test --backend kova entries/bddicken-languages/loops/loops_test.taut
taut test --backend kova entries/bddicken-languages/fibonacci/fibonacci_test.taut
taut test --backend kova entries/bddicken-languages/levenshtein/levenshtein_test.taut
taut build --backend kova --opt O3 entries/bddicken-languages/loops/run.taut -o /tmp/loops_taut
```

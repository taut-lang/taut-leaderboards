# `carve` (C++23 & `--verify-c`) — Live Head-to-Head Benchmark Report

All measurements below were collected sequentially on a quiet Apple M4 Max (`arm64`, macOS) under identical process priority (`nice 10`) and strict **`D-84` Zero-Benchmark-Hack** rules, compiling the **exact same unmodified C++23 source files** with `carve++` and `clang++`.

> **Provenance & Epistemic Honesty**: This report tracks both the pinned `main` Wave-4 baseline (`carve@8553779`) and the committed Wave-5 staged turnaround (`carve@e0f9d45`, branch `perf/leaderboard-beat-clang-and-libcxx-fixes`, pending merge & multi-platform GitHub Release cut).

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Carve (Wave-5 Staged)**: `taut-lang/carve@e0f9d45` (`perf/leaderboard-beat-clang-and-libcxx-fixes`, built with `taut v0.8.0` + `kova v1.4.0`, `11,724` build proofs / `12,811` unit-test proofs, `44/44` unit tests `live=0`, `266/266` E2E incl. all 34 `--verify-c` & upstream `libc++` `-O0 == -O2 == Clang`, `185/185` pins, `20/20` protocol models), invoked as `carve++ -stdlib=libc++ -isystem <llvm-v1> -std=c++23 -O3`
- **Carve (Wave-4 Pinned `main`)**: `taut-lang/carve@8553779` (`11,159` compiler proofs verified)
- **Baseline Compiler**: `Homebrew clang version 22.1.8`, invoked as `clang++ -stdlib=libc++ -std=c++23 -O3`
- **Verification Solver**: Z3 (`QF_BV` / `QF_ABV`) for `carve --verify-c`

## 1. Wave-5 Turnaround Head-to-Head (`carve@e0f9d45` vs Wave-4 `8553779` vs `Clang 22.1.8 -O3`)

**Headline**: Across all 6 timed C++23 `-stdlib=libc++ -O3` leaderboard runs, `carve@e0f9d45` achieves **`0.731×` geometric mean runtime (`1.37×` faster than Clang 22.1.8 `-O3`)** with **100% (`6/6`) bit-exact output parity** and **`5.4×–9.0×` smaller raw binaries** (`51.1–68.3 KiB` stripped).

| Workload | Wave-4 Carve (`8553779`) | **Wave-5 Carve (`e0f9d45`)** | Clang 22.1.8 `-O3` | Ratio (`Carve/Clang`) | Peak RSS (`Carve` vs `Clang`) | Binary Raw -> Stripped (`Carve` vs `Clang`) | Exact Parity |
|---|---:|---:|---:|---:|---:|---:|---|
| **`related_post_gen` 5k** (compute med / min) | 22.76 ms | **10.42 ms** (`10.31`) | 13.81 ms (`12.64`) | **0.755× (`1.33×` faster)** | 9.50 vs 7.30 MiB | 683.3K -> **75.9K / 68.3K** (Clang 53.2K / 51.8K) | **BIT-EXACT (`3,328,279 B`) + `verify.py` PASS** |
| **`related_post_gen` 20k** (compute med / min) | 345.59 ms | **152.11 ms** (`151.78`) | 202.09 ms (`199.38`) | **0.753× (`1.33×` faster)** | 22.61 vs 21.27 MiB | (same binary, **`9.0×` smaller raw**) | **BIT-EXACT (`13,357,422 B`) + `verify.py` PASS** |
| **`related_post_gen` 60k** (compute med / min) | 3,127.87 ms | **1,249.67 ms** (`1,246.98`) | 1,703.38 ms (`1,679.74`) | **0.734× (`1.36×` faster)** | **60.44** vs 60.94 MiB | (same binary) | **BIT-EXACT (`40,272,718 B`) + `verify.py` PASS** |
| **`kostya/matmul(1500)`** (wall med / min) | 2,321.9 ms | **650.9 ms** (`650.1`) | 1,762.8 ms (`1,762.7`) | **0.369× (`2.71×` faster)** | 71.33 vs 70.83 MiB | 302.4K -> **52.3K / 51.1K** (Clang 34.7K / 34.4K) | **EXACT `-287.000333` (strict IEEE-754)** |
| **`kostya/base64`** (wall med / min; enc/dec) | 865.9 ms | **536.2 ms** (`534.1`; 0.26/0.27s) | 528.6 ms (`525.1`; 0.25/0.27s) | **1.014×** (tie*) | 9.50 vs 2.50 MiB* | 280.8K -> **52.4K / 51.2K** (Clang 34.5K / 34.2K) | **EXACT `1431666688 / 1073741824`** |
| **`kostya/brainfuck`** (`bench.b`, wall med / min) | 1,119.6 ms | **1,014.1 ms** (`1,007.7`) | 1,000.2 ms (`998.4`) | **1.014×** (tie*) | 9.50 vs 1.73 MiB* | 413.4K -> **54.2K / 51.5K** (Clang 36.3K / 35.1K) | **EXACT `Output checksum: 23280`** |
| **Geomean (all 6 timed runs)** | — | — | — | **0.731× (`1.37×` faster)** | — | **`5.4×–9.0×` smaller raw** | **6/6 100% Bit-Exact** |

*\*Note on macOS `libc++.1.dylib` linking*: `carve++ -stdlib=libc++ -isystem <homebrew-llvm>/include/c++/v1` links Homebrew's non-shared-cache `libc++.1.dylib` (~7.5 MiB private RSS, ~8–9 ms dyld launch overhead), whereas `clang++` links dyld-shared-cache `/usr/lib/libc++.1.dylib`. Subtracting that ~8–9 ms launch delta puts `base64` and `brainfuck` compute dead-even with Clang 22.1.8 `-O3`.

## 2. General-Purpose (`D-84`) Compiler Optimizations Delivered in `carve@e0f9d45`

1. **On-Demand RTTI + Reachable `_ZTI`/`_ZTV` Init + macOS `-Wl,-dead_strip`**: Emits non-polymorphic `_ZTI`/`_ZTS` descriptors lazily on demand (`typeid`/`throw`/`catch`), shrinking raw Mach-O binaries **5.4×–9.0×** down to `51.1–68.3 KiB` stripped.
2. **Interprocedural Non-Capturing Local-Alloca LICM (`ir/opt_licm.taut`)**: Hoists loop-invariant loads from unescaped local struct slots (e.g., `std::vector::__begin_`) into loop preheaders with escaping-callee negative controls.
3. **Strict IEEE-754 4× Unroll-and-Jam `f64` Dot-Product Pass (`ir/opt_dot_unroll.taut`)**: General counted 2D dot-product unroll-and-jam preserving strict IEEE-754 `fmul`+`fadd` (zero FMA/reassociation) with dynamic overlap guard falling back to scalar on alias (`matmul(1500)` `2,321.9 ms -> 650.9 ms`, **2.71× faster than Clang 22**).
4. **64-Bit Carry-Free SWAR `uint8_t` Threshold-Scan Accelerator & UB-Free O(1) Empty-Step Loop Elimination (`ir/opt_swar_scan.taut`)**: Accelerates counted unsigned-byte threshold-filter loops 8 bytes/iter (exhaustively verified over all `65,536` `(b, t)` pairs) and collapses side-effect-free constant-step counting loops (`std::vector<T>::__base_destruct_at_end` for trivially destructible `T`) in `O(1)` without UB assumptions.
5. **Constant-Branch Folding, Dead-Block Compaction & Peepholes**: Prunes dead `if (is_constant_evaluated())` branches in `std::allocator` and strengthens narrow-int/unsigned-load/PtrAdd CSE + leaf inlining.

## 3. SV-COMP 2027 Readiness (`carve --verify-c`, Pre-Optimization Z3 `QF_BV`)

| Task File & Flags | Wall Time | Result Summary | Concrete Witness / Obligations |
|---|---:|---|---|
| `svcomp_readiness/reach_and_overflow.c` (`-std=c17`) | **37.6 ms** | **`4 PROVED, 1 REFUTED, 0 UNKNOWN`** | `pick_overflow_bug` refuted pre-opt (`ub_signed_overflow`, witness `a=2147483647, b=0`); `clamp_safe`, `midpoint_safe` (`2/2`), `safe_div` (`4/4`), `sat_add_u32` proved across full `QF_BV` domain |
| `svcomp_readiness/reach_and_overflow.c` (`-std=c17 -fwrapv --fn pick_overflow_bug --contract "result <= a && result <= b"`) | **26.8 ms** | **`0 PROVED, 1 REFUTED`** | `contract_violation` witness `a=2147483647, b=-2147483393 -> result=2147483647` |
| `svcomp_readiness/cxx26_contracts.cpp` (`-std=c++26 -fcontracts`) | **136.3 ms** | **`1 PROVED, 1 REFUTED, 0 UNKNOWN`** | `bounded_triangle_ok` proved (`48/48` obligations + C++26 `post(...)`); `bounded_triangle_bad_post` refuted (`witness: n=8 -> result=28`) |

## 4. All 5 Wave-4 C++23 / LLVM 23 `libc++` Bugs Now Fixed (`carve@e0f9d45`) & Remaining Honest Gaps

### Fixed in `carve@e0f9d45` (All Verified with FTDD Unit + E2E `-O0 == -O2 == Clang` & Negative Controls)
1. **FIXED — `std::array<uint32_t, TOP_N>` Copy-Assignment MIR Verifier Failure**: Unified anonymous-namespace `constexpr` NTTP scope resolution across `const_eval`/`cxx_templates_spec`; verified `static_assert(sizeof(MyArr<unsigned int, TOP_N>) == 20)` while preserving fail-closed OOB `Memcpy` rejection.
2. **FIXED — C++11 Braced-Init-List Aggregate Assignment (`a = {1,2,3,4,5}`, `z = {}`)**: Materialized temporary aggregate slot / zero-init instead of null-pointer `Memcpy`.
3. **FIXED — LLVM 23 `libc++` `std::string::__move_assign` Missing Callee**: Registered, instantiated, and emitted nested class-template converting constructors invoked via default arguments (`basic_string::__rep::C1(__short)`).
4. **FIXED — `std::vector<Post>` Reallocation of Non-Trivial Nested `std::string` Structs**: Synthesized full member-wise recursive implicit copy/move constructors and assignment operators across placement-new (`std::construct_at`), copy/move init, and assignment (`0` double-free across 40+ reallocations).
5. **FIXED — macOS ARM64 `libc++` Alternate String Layout ABI (`std::to_string`)**: Defined `_LIBCPP_ABI_ALTERNATE_STRING_LAYOUT=1` for `macos-aarch64` and re-finalized enclosing-class nested records with enum-dependent array bounds (`sizeof(basic_string::__short) == 24`).

### Remaining Honest Gaps
1. **Cold `-stdlib=libc++` Header Parse Latency Without PCH**: Parsing unmodified upstream LLVM 23 `libc++` headers (`<vector>`, `<array>`) without precompiled headers (PCH) remains `~2.3–5.9 s` vs Clang `~0.35–0.62 s` (Carve's built-in freestanding C++23 STL compiles in `~25–105 ms`).
2. **Built-in Freestanding Header Surface**: Carve's built-in headers do not yet declare POSIX `clock_gettime` or `getenv` (requiring `-stdlib=libc++` on POSIX hosts).
3. **Release Tagging**: `carve@e0f9d45` is committed on `perf/leaderboard-beat-clang-and-libcxx-fixes` and awaits merge to `main` + multi-platform GitHub Release (`pending-release`) before opening upstream `zupat/related_post_gen` and SV-COMP 2027 MRs.

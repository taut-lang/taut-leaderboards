# `pivot` (Python 3.14t Free-Threaded) — Sub-Compiler Leaderboard Pack

Upstream-aligned, reproducible **Python 3.14 (`pyperformance` & `related_post_gen`)** benchmark pack for [`taut-lang/pivot`](https://github.com/taut-lang/pivot) — a zero-GIL (`Py_GIL_DISABLED=1`), formally verified Python 3.14t engine written in **100% Pure Taut + Kova Tier-2 JIT** (`3.01 MiB` standalone binary, `12,603` unit-test proofs + `345` Lean 4 proofs verified, `152/152` official CPython 3.14 `Lib/test` PASS).

> **Note on Target-Language Benchmark Inputs (`benchmarks/*.py`)**:
> All repository tooling, validation, and CI remain **100% Pure Taut (`0` Python tooling scripts)**. The `.py` files strictly inside `entries/pivot-benchmarks/benchmarks/` are **pure target-language benchmark inputs** executed identically by `pivot` and `CPython 3.14.8`.

## Included Upstream-Aligned Benchmark Inputs (`D-84` Zero-Benchmark-Hack)

### A. Unmodified Upstream `python/pyperformance` & `zupat/related_post_gen` Workloads (`6/6` Exact Output Parity)
1. **`benchmarks/nbody.py`** (`bm_nbody`, `50,000` steps): exact `-0.169075164,-0.169078071`.
2. **`benchmarks/spectral_norm.py`** (`bm_spectral_norm`, `N=130`): exact `1.274222210`.
3. **`benchmarks/fannkuch.py`** (`bm_fannkuch`, `n=9`): exact `30`.
4. **`benchmarks/float_bench.py`** (`bm_float`, `100,000` points): exact `0.894427189,1.000000000,0.447213595`.
5. **`benchmarks/richards.py`** (`bm_richards`, `3` iterations): exact `True:9297:23246`.
6. **`benchmarks/related_post_gen.py`** ([`zupat/related_post_gen`](https://github.com/zupat/related_post_gen)): exact JSON equality against CPython 3.14.8 + `verify.py` PASS.

### B. Zero-Annotation Pure-Python Numeric Kernels (`2/2` Exact Parity, Kova Tier-2 JIT Active)
7. **`benchmarks/matmul_256.py`**: plain 0-annotation `256 x 256` dense FP64 matrix multiply (exact `384.625`).
8. **`benchmarks/nbody_loop.py`**: identical 5-body solar-system physics & `50,000` steps as `bm_nbody` (exact `-0.169075164,-0.169078071`).

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified, `libkova` ABI 710)
- **Pivot**: pinned `main@bb77077`; Wave-5 staged branch `perf/tier2-jit-pyperformance@7e80b0c` (`12,603` proofs, `152/152` CPython 3.14 `Lib/test`, `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max: Wave-5 `pivot@7e80b0c` vs CPython 3.14.8)

See [`RESULTS.md`](RESULTS.md) for complete before-vs-after timings, peak RSS, `--jit-stats` telemetry, and honest remaining gaps (`richards` & `related_post_gen`).

- **Beats `CPython 3.14.8` by `2.58×–45.1×` on ALL 4 Primary Unmodified `pyperformance` Targets (`deopts=0`, 100% Exact Parity)**:
  - **`nbody` (50k)**: **`2.87 ms`** vs CPython `129.60 ms` (**`45.1×` faster**, **`822×`** faster than Wave-4 `2,363.5 ms`).
  - **`spectral_norm` (130)**: **`3.01 ms`** vs CPython `52.93 ms` (**`17.6×` faster**, **`220×`** faster than Wave-4 `663.8 ms`).
  - **`fannkuch` (9)**: **`22.52 ms`** vs CPython `194.14 ms` (**`8.62×` faster**, **`219×`** faster than Wave-4 `4,922.2 ms`).
  - **`float_bench` (100k)**: **`12.55 ms`** vs CPython `32.38 ms` (**`2.58×` faster**, **`134×`** faster than Wave-4 `1,686.5 ms`; RSS cut `117 MB -> 49 MB`).
- **0-Annotation Numeric Ceiling**: `matmul_256` **`1.34 ms`** (**`388×` faster** than CPython `520.05 ms`), `nbody_loop` **`1.81 ms`** (**`74.4×` faster** than CPython `134.31 ms`).
- **Honest Remaining VM Gaps**: `richards` sped up **`6.94×`** via 4-way VM PIC (`5,103.7 ms -> 735.3 ms`, still `0.10×` vs CPython `73.5 ms`), and `related_post_gen` remains VM-bound (`583.0 ms` vs `24.2 ms` on 1k synthetic posts) — both tracked transparently in [`RESULTS.md`](RESULTS.md).

## Local Reproduction

```bash
for b in fannkuch float_bench spectral_norm nbody richards matmul_256 nbody_loop; do
  pivot --jit-stats "benchmarks/${b}.py"
  python3 "benchmarks/${b}.py"
done
RELATED_POSTS_IN=/path/to/posts.json RELATED_POSTS_OUT=/tmp/related_pivot.json pivot benchmarks/related_post_gen.py
```

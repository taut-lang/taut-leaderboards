# `pivot` (Python 3.14t Free-Threaded) — Wave-4 Sub-Compiler Leaderboard Pack

Upstream-aligned, reproducible **Python 3.14 (`pyperformance` & `related_post_gen`)** benchmark pack for [`taut-lang/pivot`](https://github.com/taut-lang/pivot) — a zero-GIL (`Py_GIL_DISABLED=1`), formally verified Python 3.14t engine written in **100% Pure Taut + Kova Tier-2 JIT** (`3.35 MiB` standalone binary, `11,427` compiler proofs + `345` Lean 4 proofs verified).

> **Note on Target-Language Benchmark Inputs (`benchmarks/*.py`)**:
> All repository tooling, validation, and CI remain **100% Pure Taut (`0` Python tooling scripts)**. The `.py` files strictly inside `entries/pivot-benchmarks/benchmarks/` are **pure target-language benchmark inputs** executed identically by `pivot`, `CPython 3.14.8`, and `CPython 3.14.7t`.

## Included Upstream-Aligned Benchmark Inputs (`D-84` Zero-Benchmark-Hack)

### A. Unmodified Upstream `python/pyperformance` & `zupat/related_post_gen` Workloads (`6/6` Exact Output Parity)
1. **`benchmarks/fannkuch.py`** ([`python/pyperformance`](https://github.com/python/pyperformance) `bm_fannkuch`, `n=9`): exact `30`.
2. **`benchmarks/float_bench.py`** (`bm_float`, `100,000` points): exact `0.894427189,1.000000000,0.447213595`.
3. **`benchmarks/spectral_norm.py`** (`bm_spectral_norm`, `N=130`): exact `1.274222210`.
4. **`benchmarks/nbody.py`** (`bm_nbody`, `50,000` steps): exact `-0.169075164,-0.169078071`.
5. **`benchmarks/richards.py`** (`bm_richards`, `3` iterations): exact `True:9297:23246`.
6. **`benchmarks/related_post_gen.py`** ([`zupat/related_post_gen`](https://github.com/zupat/related_post_gen), official `5k` `posts.json`): `verify.py` **PASS** and exact JSON equality against CPython 3.14.8.

### B. Zero-Annotation Pure-Python Numeric Kernels (`2/2` Exact Parity, Kova Tier-2 JIT Active)
7. **`benchmarks/nbody_loop.py`**: identical 5-body solar-system physics & `50,000` steps as `bm_nbody` (exact `-0.169075164,-0.169078071`) expressed with flat `list[float]` loops (zero Pivot annotations).
8. **`benchmarks/matmul_256.py`**: plain 0-annotation `256 x 256` dense FP64 matrix multiply (exact `384.625`).

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified, `libkova` ABI 710)
- **Pivot**: `main@bb77077` (`11,427` compiler proofs verified; `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max vs CPython 3.14.8 & CPython 3.14.7t)

See [`RESULTS.md`](RESULTS.md) for complete 5-run median timings, peak RSS, `--jit-stats` telemetry, and honest JIT coverage gap analysis.

- **8 / 8 (`100%`) Byte-Exact Output Parity** across `pivot`, `CPython 3.14.8`, and `CPython 3.14.7t` (including upstream `verify.py` PASS on `related_post_gen` 5k).
- **Automatic 0-Annotation Kova Tier-2 JIT Speedups**:
  - `matmul_256`: **`1.49 ms`** vs CPython 3.14.8 `650.82 ms` (**`437.0x` faster**, **`509.4x` vs 3.14t**, `0` deopts).
  - `nbody_loop (50k)`: **`1.94 ms`** vs CPython 3.14.8 `163.76 ms` (**`84.4x` faster**, **`92.8x` vs 3.14t**, exact same `-0.169075164,-0.169078071` physics as `bm_nbody`, `0` deopts).
- **2.3x–3.0x Lower Peak RSS on 4/5 Unmodified `pyperformance` Benchmarks**: `fannkuch` **`5.86 MiB`** vs `14.61 MiB`, `nbody` **`6.11 MiB`** vs `14.95 MiB`, `richards` **`6.84 MiB`** vs `15.77 MiB`, `spectral_norm` **`10.42 MiB`** vs `14.61 MiB`.
- **Honest Tier-2 JIT Coverage Gap on Unmodified `pyperformance` & `related_post_gen`**: Unmodified `bm_nbody`, `bm_spectral_norm`, `bm_fannkuch`, `bm_float`, `bm_richards`, and `related_post_gen` currently fall back to Pivot's adaptive bytecode VM (`0.01x–0.09x` vs CPython 3.14.8) because Tier-2 JIT does not yet lower nested tuple-unpacking loops, `enumerate`/`zip`, reverse-step slice assignment, `__slots__` method inlining, polymorphic class dispatch, or `defaultdict` — tracked transparently in [`RESULTS.md`](RESULTS.md).

## Local Reproduction

```bash
for b in fannkuch float_bench spectral_norm nbody richards matmul_256 nbody_loop; do
  pivot --jit-stats "benchmarks/${b}.py"
  python3 "benchmarks/${b}.py"
done
RELATED_POSTS_IN=/path/to/posts.json RELATED_POSTS_OUT=/tmp/related_pivot.json pivot benchmarks/related_post_gen.py
```

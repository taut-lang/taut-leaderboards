# `pivot` (Python 3.14t) — Live Head-to-Head Benchmark Report (`pivot` vs CPython 3.14.8 / 3.14.7t)

All measurements below were collected sequentially on a quiet Apple M4 Max (`arm64`, macOS) under identical process priority (`nice 10`) and strict **`D-84` Zero-Benchmark-Hack** rules, executing the **exact same unmodified Python files** on `pivot` and `CPython 3.14.8` (plus Wave-4 baseline `CPython 3.14.7t` free-threaded).

> **Provenance & Epistemic Honesty**: This report tracks both the pinned `main` Wave-4 baseline (`pivot@bb77077`) and the committed Wave-5 staged turnaround (`pivot@7e80b0c`, branch `perf/tier2-jit-pyperformance`, pending merge & multi-platform GitHub Release cut).

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Pivot (Wave-5 Staged)**: `taut-lang/pivot@7e80b0c` (`perf/tier2-jit-pyperformance`, `Py_GIL_DISABLED=1`, built with `taut v0.8.0` + `kova v1.4.0`, `3.01 MiB` binary [`3,153,256 B`], `10,924` L0 + `837` L1-Z3 proofs in `cmd/pivot`, `12,603` unit-test proofs, `51/51` unit tests `live=0`, `59/59` `run_tests`, `52/52` `run_py_conformance`, **`152/152` official CPython 3.14 `Lib/test`** [`4,808/5,666` methods, `0` FAIL, `--stdlib-strict`], `144/144` pins, `96/96` A-09 RT roots)
- **Pivot (Wave-4 Pinned `main`)**: `taut-lang/pivot@bb77077` (`11,427` compiler proofs verified)
- **Baseline**: `CPython 3.14.8` (standard CPython; Wave-4 also compared `CPython 3.14.7t`)

## 1. Wave-5 Turnaround Head-to-Head (`pivot@7e80b0c` vs Wave-4 `bb77077` vs `CPython 3.14.8`)

**Headline**: All **4/4 primary unmodified `python/pyperformance` numeric/algorithmic targets** (`nbody`, `spectral_norm`, `fannkuch`, `float_bench`) now compile into Kova Tier-2 native code with **`jit_deopts=0`** and beat `CPython 3.14.8` by **`2.58×` to `45.1×`** (with `richards` also sped up **`6.94×`** via 4-way VM PIC, and `matmul_256` / `nbody_loop` at **`388×` / `74.4×`**).

Apple M4 Max, best of 3 runs, 100% exact output parity:

| Benchmark | Arg | CPython 3.14.8 (ms) | Wave-4 Pivot `bb77077` (ms) | **Wave-5 Pivot `7e80b0c` (ms)** | Speedup vs Baseline | Speedup vs CPython 3.14.8 | `compiled_fns` / `jit_calls` / `deopts` | Max RSS (MB) | Output Parity |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| **`nbody`** (unmodified `bm_nbody`) | 50,000 | 129.60 | 2,363.52 | **2.87** | **822×** | **45.1× faster** | `3 / 8 / 0` | **11.7** (`5.1` footprint) | **EXACT** (`-0.169075164,-0.169078071`) |
| **`spectral_norm`** (unmodified `bm_spectral_norm`) | 130 | 52.93 | 663.76 | **3.01** | **220×** | **17.6× faster** | `2 / 5,840 / 0` | **10.9** (`4.3` footprint) | **EXACT** (`1.274222210`) |
| **`fannkuch`** (unmodified `bm_fannkuch`) | 9 | 194.14 | 4,922.19 | **22.52** | **219×** | **8.62× faster** | `1 / 2 / 0` | **11.7** (`5.2` footprint) | **EXACT** (`30`) |
| **`float_bench`** (unmodified `bm_float`) | 100,000 | 32.38 | 1,686.50 | **12.55** | **134×** | **2.58× faster** | `2 / 67 / 0` | **49.0** (down from `117.0`) | **EXACT** (`0.894427189,1.000000000,0.447213595`) |
| `richards` (unmodified `bm_richards`) | 3 | **73.52** | 5,103.65 | **735.27** | **6.94×** | `0.10×` (VM PIC) | `0 / 0 / 0` (`spec=158`) | **6.6** (`4.1` footprint) | **EXACT** (`True:9297:23246`) |
| **`matmul_256`** (0-annot) | 256 | 520.05 | 1.31 | **1.34** | ~1.0× | **388× faster** | `1 / 2 / 0` | **13.4** (`6.9` footprint) | **EXACT** (`384.625`) |
| **`nbody_loop`** (0-annot) | 50,000 | 134.31 | 1.82 | **1.81** | ~1.0× | **74.4× faster** | `2 / 6 / 0` | **11.6** (`5.1` footprint) | **EXACT** (`-0.169075164,-0.169078071`) |
| `related_post_gen` (`1k` synthetic posts) | 1,000 | **24.15** | — | 583.04 | — | `0.04×` (VM fallback) | `3 / 12 / 0` (`spec=312`) | **22.3** (`15.9` footprint) | **BYTE-EXACT JSON** |

## 2. General-Purpose (`D-84`) Tier-2 JIT, OSR & VM PIC Capabilities Delivered in `pivot@7e80b0c`

1. **Recursive Sequence Schemas, `OP_UNPACK_SEQ`, `enumerate`/`zip`, Fractional `**` & Leaf Inlining (`jit/py_tier2_schema.taut`)**: Entry-validated recursive container schemas with zero-allocation virtual pairs and guarded deopt; Tier-2 lowering for `enumerate(seq[, start])`, `zip(a, b)`, fractional powers (`x**0.5`, `x**-0.5`, `x**1.5`, `x**-1.5` with sign/zero deopt guards), and intra-module leaf-helper KBC inlining invalidated on global rebinding (`bm_nbody` **`822×` faster**, `bm_spectral_norm` **`220×` faster**).
2. **Non-Escaping Stack Lists, Exact Slices, `.insert`/`.pop` & Stack-Merge CFG (`jit/py_tier2_local_list.taut`)**: Stack-allocated `JTY_LOCAL_LIST_I64` (`<= 256` elements) for `list(range(...))` and list copies with exact CPython slice index normalization/copy/assignment, `.insert`/`.pop`, and guarded deopt on `step == 0`/size mismatch/OOB/`> 256` (`bm_fannkuch` **`219×` faster**).
3. **`__slots__`, Pure `math` Libm, Monomorphic Method Inlining & 360B Inline-`sdict` Instances (`jit/py_tier2_method.taut`, `runtime/rt_fast.taut`)**: Generalized `ClassShapeDesc` for `__slots__` (`+72`), direct IEEE-754 `math.{sin,cos,tan,exp,log}` libm calls, monomorphic method inlining across Tier-2 & multi-function OSR, and single-block 360B inline-`sdict` allocation with lazy `GC_TRACKED` and cyclic-GC/weakref soundness (`bm_float` **`134×` faster**, RSS cut **`117.0 MB -> 49.0 MB`**).
4. **4-Way VM Polymorphic Inline Cache (PIC) & Fused 0/1/2-Arg Method Dispatch (`vm/vm_pic.taut`)**: 4-way PIC (`160B`/slot) for `OP_LOAD_ATTR_CACHED` / `OP_STORE_ATTR` guarded by `CTRL_CLASS_VER`, `CLS_FLAG_SIMPLE_ATTR`, and `shape_id`, plus zero-`BoundMethod`-allocation fused method calls (`bm_richards` **`6.94×` faster**: `5,103.65 ms -> 735.27 ms`).

## 3. Honest Remaining Gaps (Tracked Transparently)

1. **Polymorphic Subclass Dispatch in Tier-2 (`bm_richards`)**: While 4-way VM PIC sped up `bm_richards` by **`6.94×`** (`5,103.65 ms -> 735.27 ms`), `richards` exercises deep polymorphic virtual dispatch (`Task.fn`) across 5 task subclasses and stays in the bytecode VM (`0.10×` vs CPython `73.52 ms`). Adding polymorphic inline-cache guards inside Tier-2 JIT will close `richards`.
2. **Dict / `defaultdict` Heavy Loops (`related_post_gen`)**: `related_post_gen` remains dominated by `defaultdict(list)` string-key hashing and dynamic list growth in the VM (`583.04 ms` vs CPython `24.15 ms` on 1k synthetic posts; Wave-4 `5k` measured `33.09 s` vs CPython `674 ms`). Specializing string-keyed `dict`/`defaultdict` lookup and typed-list append in Tier-2/OSR is tracked for the next JIT wave.
3. **Release Tagging**: `pivot@7e80b0c` is committed on `perf/tier2-jit-pyperformance` and awaits merge to `main` + multi-platform GitHub Release (`pending-release`) before publishing external `pyperformance` JSON scorecards.

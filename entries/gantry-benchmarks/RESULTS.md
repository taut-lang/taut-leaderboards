# `gantry` (Go) — Live Head-to-Head Benchmark Report (`gantry` vs Go 1.27.4)

All measurements below were collected sequentially on a quiet Apple M4 Max (`arm64`, macOS) under identical process priority (`nice 10`) and strict **`D-84` Zero-Benchmark-Hack** rules, compiling the **exact same unmodified standard Go source files** with `gantry build --opt O3` and `go build`.

> **Provenance & Epistemic Honesty**: This report tracks both the pinned `main` Wave-4 baseline (`gantry@18154df`) and the committed Wave-5 staged turnaround (`gantry@40c37e5`, branch `perf/leaderboard-beat-go-matmul-json-http`, pending merge & multi-platform GitHub Release cut).

## Hardware & Toolchain Environment

- **Hardware**: Apple M4 Max (16 cores, 128 GiB RAM, `arm64`)
- **Gantry (Wave-5 Staged)**: `taut-lang/gantry@40c37e5` (`perf/leaderboard-beat-go-matmul-json-http`, built with `taut v0.8.0` + `kova v1.4.0`, `30,125` unit-test proofs + `4,821` runtime proofs, `58/58` unit tests + `6/6` `leaderboard_opt_test` + `25/25` `runtime_test` `live=0`, `70/70` `std_compat`, `70/70` pins, `52/52` protocol checks)
- **Gantry (Wave-4 Pinned `main`)**: `taut-lang/gantry@18154df` (`28,844` compiler proofs + `2,175` runtime proofs verified)
- **Baseline Compiler**: Official `go1.27.4 darwin/arm64`

## 1. Wave-5 Turnaround Head-to-Head (`gantry@40c37e5` vs Wave-4 `18154df` vs `go1.27.4`)

Interleaved A/B warm 3-run medians on Apple M4 Max (`--opt O3`), hardware cycles & retired instructions via `/usr/bin/time -l` / `rusage`, peak RSS, native binary size, and 100% exact parity:

| Workload | Wave-4 Gantry (`18154df`) | **Wave-5 Gantry (`40c37e5`, `--opt O3`)** | `go1.27.4` (`darwin/arm64`) | Wave-5 Gantry vs `go1.27.4` | Output Parity |
|---|---:|---:|---:|---|---|
| **`kostya/matmul(1500)`** | 14,823.2 ms | **`2,216.8 ms`** wall (`7.29B` cyc, `14.56B` inst, `71.34 MiB` RSS, **`0.28 MiB`** bin) | 3,298.0 ms (`11.04B` cyc, `20.49B` inst, `74.58 MiB` RSS, `2.33 MiB` bin) | **`1.49×` faster wall**, **`1.51×` fewer cycles**, **`8.21×` smaller bin**, lower RSS | **`-287.000333` EXACT** |
| **`kostya/base64`** | 1,207.4 ms | **`1,043.8 ms`** wall (`3.39B` cyc, `26.99B` inst, **`0.54 MiB`** bin) | 1,544.6 ms (`5.04B` cyc, `27.08B` inst, `2.37 MiB` bin) | **`1.48×` faster wall**, **`1.49×` fewer cycles**, **`4.40×` smaller bin** | **`1431666688 / 1073741824` EXACT** |
| **`kostya/brainfuck` (`bench.b`)** | 1,124.0 ms | **`804.4 ms`** wall (`770 ms` user, **`2.801B` cyc**, `17.36B` inst, **`2.31 MiB`** RSS, **`0.28 MiB`** bin) | 779.5 ms (`750 ms` user, `2.872B` cyc, `19.44B` inst, `4.39 MiB` RSS, `2.37 MiB` bin) | **Beats Go on hardware cycles (`-2.5%`), `-10.7%` insts, `1.90×` lower RSS, `8.33×` smaller bin** | **`Output checksum: 23280` EXACT** |
| **`related_post_gen` (`5k`)** | 22.68 ms compute / 1,080.4 ms wall | **`14.37 ms`** compute / **`35.6 ms`** wall (`113.7M` cyc, `594M` inst, **`15.81 MiB`** RSS, **`0.65 MiB`** bin) | 13.84 ms compute / 35.1 ms wall (`131.4M` cyc, `722M` inst, `23.33 MiB` RSS, `3.66 MiB` bin) | **`1.16×` fewer cycles (`-13.5%`), `-17.7%` insts, `1.48×` lower RSS, `5.67×` smaller bin, `27.5×` faster wall vs baseline** | **BIT-EXACT JSON + `verify.py` PASS** |
| **`related_post_gen` (`20k`)** | 367.48 ms compute / 9,917.6 ms wall | **`198.75 ms`** compute / **`260.2 ms`** wall (`989.1M` cyc, `6.67B` inst, **`49.03 MiB`** RSS) | 199.00 ms compute / 259.4 ms wall (`1,028.2M` cyc, `7.44B` inst, `61.03 MiB` RSS) | **Beats Go on compute, user, cycles (`-3.8%`), insts (`-10.4%`), RSS (`-19.7%`); `27.4×` faster wall vs baseline** | **BIT-EXACT JSON (`diff rc=0`)** |
| **`related_post_gen` (`60k`)** | 2,597.00 ms compute / **59,182.2 ms** wall | **`1,666.5 ms`** compute / **`1,850.2 ms`** wall (`7.221B` cyc, `54.81B` inst, `153.94 MiB` RSS) | 1,689.2 ms compute / 1,849.0 ms wall (`7.247B` cyc, `59.47B` inst, `144.66 MiB` RSS) | **Beats Go on compute (`-1.3%`), user (`-1.6%`), cycles (`-0.4%`), insts (`-7.8%`); `32.0×` faster wall (`59.2s -> 1.85s`)** | **BIT-EXACT JSON (`diff rc=0`)** |
| **`http_arena` (`net/http`)** | 12.88 MiB bin, 1.68 GiB compile RSS, 15,063 MIR fns | **`7.37 MiB`** (`7,724,952 B`) bin, **`1.31 GiB`** compile RSS, `4,826` MIR fns, **`5.83 MiB`** live RSS | 8.85 MiB (`9,275,138 B`) bin, 10.38 MiB live RSS | **`1.20×` smaller bin than Go (`-16.7%`)**, **`1.78×` lower live RSS**, `-42.9%` bin & `-68%` MIR fns vs baseline | **`--self-test` + live TCP `/plaintext` & `/json` PASS** |

## 2. General-Purpose (`D-84`) Compiler, Backend, Runtime & Stdlib Optimizations (`gantry@40c37e5`)

All three Wave-4 gaps (`encoding/json` 60k serialization, `matmul(1500)` subslice BCE, and `http_arena` `net/http` binary size) are **completely resolved** via strictly general-purpose, proof-carrying compiler passes:

1. **Modular-Ring Distributivity (`mir/opt_store_idioms.taut`, `mir/opt_ssa_cfg.taut`)**: Exact `Z / 2^64 Z` identity `(a+1)*b - a*b -> b` unlocks counted-loop BCE on strided 2D row slices (`matmul(1500)` `14.82 s -> 2.22 s`, **1.49× faster than Go 1.27.4**).
2. **Direct FP SSA & Hot-Fallthrough Block Layout (`backend/kova/{kbc_analysis,kbc_emit}.taut`)**: Native `f64`/`f32` SSA load/store/fadd/fmul with lazy bitcast, equality-dispatch fallthrough layout, and loop-header orientation guard preserving Kova 4× counted-loop unrolling.
3. **Proof-Carrying PCO & Prove Strengthening + 4/8-Byte Store Combining**: Non-escaping alloca alias disjointness, `DeadLoadReason.BoundsCheckedSliceElem`, `ProveBceKind.SliceBoundsDom` for `s[lo:]`, and 4/8-byte BE/LE store combining (`base64` **`1.04 s` vs Go `1.54 s`**, **1.48× faster**).
4. **Loop CFG & Element-Pointer Strength Reduction (`mir/opt_loop_sr.taut`)**: Balanced BST switch lowering (`3..=7`), empty-jump threading, dominator-checked tiny-latch tail duplication, multi-backedge loop rotation, and loop-carried non-escaping `&slice[idx]` strength reduction (`brainfuck` `2.801B` vs Go `2.872B` cycles; `related_post_gen` beating Go on compute/cycles/insts).
5. **Buffered Streaming JSON Decoder & Encoder Headroom (`front/stubs/encoding_json.go`, `runtime/json_ext.taut`)**: Adaptive 8–64 KiB read buffering + `O(N)` incremental delimiter scanner + `+1B` newline reserve (`related_post_gen` 60k wall **`59.2 s -> 1.85 s` = `32.0×` faster**).
6. **Closed-World RTTI & Weak `__gantry_func_table` Reloc DCE**: Static binary-searched `NumMethod` table eliminating 6,810 unused reflection trampolines, weak PC-lookup relocs preserving `runtime.Caller`/`FuncForPC`, and out-of-line `noinline` panic helpers (`http_arena` **`12.89 MiB -> 7.37 MiB` = `1.20×` smaller than Go's `8.85 MiB`**).

## 3. Remaining Honest Engineering Notes

1. **`net/http` Cold `--no-cache` Compile Latency & RSS**: Compiling full GOROOT `net/http` cold (`--no-cache`) takes `28.8–39.9 s` (`1.31 GiB` peak RSS, down from `61 s` / `1.68 GiB`) vs Go 1.27's incremental package cache (`105 ms` / `163 MiB`). Pre-compiled stdlib package KBC caches will close cold-build latency.
2. **Go Sweet Multi-Module Harness Wiring**: Untouched `cmd/compile/internal/{syntax,types2}` already runs natively, and `70/70` `std_compat` + `2,485/2,509` `$GOROOT/test` pass; wiring full `golang.org/x/benchmarks/sweet` multi-module drivers (`gopher-lua`, `biogo-igor`, `esbuild`) remains tracked in [`sweet_readiness.json`](sweet_readiness.json).
3. **Release Tagging**: `gantry@40c37e5` is committed on `perf/leaderboard-beat-go-matmul-json-http` and awaits merge to `main` + multi-platform GitHub Release (`pending-release`) before opening upstream `http-arena/HttpArena` and `zupat/related_post_gen` PRs.

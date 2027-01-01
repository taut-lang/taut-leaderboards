# `taut-leaderboards` — External Public Leaderboard Operations & CI Tracker

> Auto-generated from [`registry/boards.json`](registry/boards.json) by the **100% Pure-Taut** CLI (`tools/leaderboards/`). Do not edit tables manually.

Central public operations hub managing **Taut** (`taut`, `kova`, `taut-lean`) and sub-compiler/runtime (**C++ `carve`**, **Python `pivot`**, **Go `gantry`**, **Wasm 3.0 `wasmvm`**) submissions across external public leaderboards under strict **`D-84` Zero-Benchmark-Hack** rules.

- **Live GitHub Pages Portal**: [`https://taut-lang.github.io/taut-leaderboards/`](https://taut-lang.github.io/taut-leaderboards/) (auto-built from `registry/boards.json` by `tools/leaderboards/pages_render.taut` via [`pages.yml`](.github/workflows/pages.yml)).
- **100% Pure-Taut Dogfooding (`0` Python)**: Registry schema validation, `README.md` sync, GitHub Pages HTML generation, public/private firewall checks, and daily GitHub API upstream monitoring all run as formally verified Pure-Taut code compiled by `taut v0.8.0` + `kova v1.4.0`.
- **Companion R&D Arena**: [`taut-lang/taut-arena`](https://github.com/taut-lang/taut-arena) ([Live Pages Dashboard](https://taut-lang.github.io/taut-arena/) — 12-Language Peer Arena & `taut_net` vs `cleverNet` HTTP/TLS/QUIC Race).
- **Automated CI Governance** (`ubuntu-latest` only):
  - [`ci.yml`](.github/workflows/ci.yml): runs `taut fmt --check`, `taut check`, `taut test --backend kova`, builds `taut-leaderboards`, validates [`registry/boards.json`](registry/boards.json) + mirrors + firewall, and checks `README.md` sync on every push/PR.
  - [`monitor.yml`](.github/workflows/monitor.yml): daily GitHub API audit verifying upstream PR review status, upstream CI checks, repo archival status, and new `taut-lang/*` release drift.

## Live Portfolio Summary (2027-01-01)

- **Total Tracked Boards**: **21** (`merged`: **3**, `submitted (PR open)`: **6**, `queued (PR-ready)`: **7**, `planned`: **5**)
- **Balanced Coverage Across All 4 Strategic Directions & All Sub-Compilers**:
  - **Systems & Web**: `2` boards (`taut`)
  - **Formal Verification**: `4` boards (`taut-lean`, `taut`, `carve verify-c`)
  - **Multi-Language / Community Reach**: `6` boards (`taut`, `carve`, `gantry`, `pivot`)
  - **Sub-Compilers & Runtimes**: `9` boards (`wasmvm`, `carve` C++, `gantry` Go, `pivot` Python, `kova` Wasm32)

---

## 1. Live Submitted Leaderboards

| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [HttpArena (http-arena.com) — Taut](https://http-arena.com/) | Systems & Web | `taut (std.net.http)` | ✅ Merged | [PR #2175](https://github.com/http-arena/HttpArena/pull/2175) | `taut=v0.8.0` | MERGED 2026-12-30 (@MDA2AV approved): Official 8/8 PASS (baseline 4.18M RPS, async 2.49M, latency-1m 998k p99=163us, connections-1m 1M/1M 0 err p99=73us, Composite 4602.2 #20/56); Http11Probe 170/170 |
| [Lean Kernel Arena (arena.lean-lang.org) — taut-lean](https://arena.lean-lang.org/checker/taut-lean/) | Formal Verification | `taut-lean` | ✅ Merged | [PR #598](https://github.com/leanprover/lean-kernel-arena/pull/598) | `taut=v0.8.0`, `kova=v1.4.0`, `taut-lean=02eb58e0f1` | MERGED 2026-12-27 & LIVE at arena.lean-lang.org/checker/taut-lean/: Soundness 233/234 (0 false accepts), Corner 12/12, Completeness 259/268 (honest gaps: cedar 1 ❌, mathlib 💥, std 2.78 min tracked in taut-lean#32); 0 unsafe{} |
| [Web Frameworks Benchmark (the-benchmarker) — Taut](https://web-frameworks-benchmark.vercel.app/) | Systems & Web | `taut (std.net.http / taut-web)` | ✅ Merged | [PR #11099](https://github.com/the-benchmarker/web-frameworks/pull/11099) | `taut=v0.8.0`, `kova=v1.4.0` | MERGED 2026-12-27 (@waghanza approved): Upstream V2 Cucumber CI 4/4 ALL-GREEN (1m19s on 1st push); 246/246 V2 conformance; 4,543 proofs (1,098 BCE); 205 KB bin; 0 unsafe{} |
| [Wasm CoreMark Leaderboard — WasmVM](https://wasm3.github.io/wasm-coremark/) | Sub-Compilers & Runtimes | `wasmvm` | 🟡 Submitted (PR Open) | [PR #7](https://github.com/wasm3/wasm-coremark/pull/7) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=v0.1.0` | PR #7 LIVE (wasmvm v0.1.0 published!): CoreMark 55,127 warm / 56,094 nice 0 (beats Bun 53,666, Node 51,452, Wasmtime 50,775, Deno 46,820); 2.21 MiB CLI + 2.37 MiB libwasmvm.a (14 C-ABI exports), 3.25 MiB warm RSS, 100% Wasm 3.0 |
| [Related Post Gen Benchmark — Taut](https://github.com/zupat/related_post_gen) | Multi-Language / Community Reach | `taut (std.json + Kova)` | 🟡 Submitted (PR Open) | [PR #631](https://github.com/zupat/related_post_gen/pull/631) | `taut=v0.8.0`, `kova=v1.4.0` | verify.py PASS 5k/20k/60k (bit-exact); 3,311 proofs (726 BCE); pinned v0.8.0+v1.4.0 32.5-38.1ms / 114 KB bin (0 unsafe{}); staged kova+tautc 1.35-2.01x faster |
| [Vericoding Benchmark (AI Formal Code Synthesis)](https://github.com/Beneficial-AI-Foundation/vericoding) | Formal Verification | `taut + taut skill` | 🟡 Submitted (PR Open) | [PR #323](https://github.com/Beneficial-AI-Foundation/vericoding/pull/323) | `taut=v0.8.0`, `kova=v1.4.0` | PR #323 LIVE: 26/26 numpy_simple seed specs PASS (362 proofs: 257 L0 + 105 L1-Z3, 286 Farkas kernel audited, 57 BCE, 62 ovf-free, 9 div-nonzero, 0 unsafe{}); 14/14 adversarial mutants rejected fail-closed; 165/165 pytest PASS; lint_style 0.9.0 0 violations |
| [Wasmi Benchmarks & Sightglass — WasmVM](https://github.com/wasmi-labs/wasmi-benchmarks) | Sub-Compilers & Runtimes | `wasmvm` | 🟡 Submitted (PR Open) | [PR #62](https://github.com/wasmi-labs/wasmi-benchmarks/pull/62) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=v0.1.1` | PR #62 LIVE (wasmvm v0.1.1 SHA-256-pinned): 56/56 Criterion --test PASS (28/28 JIT + 28/28 real interpreter), CoreMark JIT 36,527–37,113 (beats V8 35,333), 6/6 Rust C-ABI v101 unit tests + 0 clippy warnings, libwasmvm.a + wasmvm.h shipped across 3 platforms |
| [Languages Benchmark (benjdd.com) — Taut, Carve, Gantry & Pivot](https://benjdd.com/languages2) | Multi-Language / Community Reach | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🟡 Submitted (PR Open) | [PR #441](https://github.com/bddicken/languages/pull/441) | `taut=v0.8.0`, `kova=v1.4.0` | PR #441 LIVE: 8/8 upstream check-output.sh PASS (Kova & LLVM -O3, 0 unsafe{}, lint_style 0.9.0 0 violations); loops Kova 57.3ms min (within 2.9% of C, 1.44x < LLVM); fib(37) LLVM 46.9ms (ties C/C++); lev Kova 98.7ms; hello 35.7 KB |
| [Programming Language Benchmarks (hanabi1224) — Taut & Sub-Compilers](https://programming-language-benchmarks.vercel.app/) | Multi-Language / Community Reach | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🟡 Submitted (PR Open) | [PR #512](https://github.com/hanabi1224/Programming-Language-Benchmarks/pull/512) | `taut=v0.8.0`, `kova=v1.4.0` | PR #512 LIVE: 20/20 byte-exact _out diffs PASS on Ubuntu 22.04 x86_64 (taut/kova + taut/llvm via taut-ci-env Docker, GLIBC_2.34, 0 unsafe{}); binarytrees(18) 441-475ms (2.85-3.07x < Go); mandelbrot(5000) 992ms-1.02s (2.5x < Go, strict IEEE-754); spectral-norm(4000) 458ms (< Go) |

---

## 2. Immediate T1 Submission Queue (Next 3 PRs)

| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|

---

## 3. Formal Verification Arenas (Core Differentiation)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Lean Kernel Arena (arena.lean-lang.org) — taut-lean](https://arena.lean-lang.org/checker/taut-lean/) | `submitted` | `taut-lean` | ✅ Merged | [PR #598](https://github.com/leanprover/lean-kernel-arena/pull/598) | `taut=v0.8.0`, `kova=v1.4.0`, `taut-lean=02eb58e0f1` | MERGED 2026-12-27 & LIVE at arena.lean-lang.org/checker/taut-lean/: Soundness 233/234 (0 false accepts), Corner 12/12, Completeness 259/268 (honest gaps: cedar 1 ❌, mathlib 💥, std 2.78 min tracked in taut-lean#32); 0 unsafe{} |
| [Vericoding Benchmark (AI Formal Code Synthesis)](https://github.com/Beneficial-AI-Foundation/vericoding) | `submitted` | `taut + taut skill` | 🟡 Submitted (PR Open) | [PR #323](https://github.com/Beneficial-AI-Foundation/vericoding/pull/323) | `taut=v0.8.0`, `kova=v1.4.0` | PR #323 LIVE: 26/26 numpy_simple seed specs PASS (362 proofs: 257 L0 + 105 L1-Z3, 286 Farkas kernel audited, 57 BCE, 62 ovf-free, 9 div-nonzero, 0 unsafe{}); 14/14 adversarial mutants rejected fail-closed; 165/165 pytest PASS; lint_style 0.9.0 0 violations |
| [SV-COMP 2027 (Software Verification Competition) — Carve](https://sv-comp.sosy-lab.org/) | `T1-formal` | `carve (C/C++ verify-c) + taut` | 🔜 Queued (Next) | [sosy-lab/benchmarking/fm-tools](https://gitlab.com/sosy-lab/benchmarking/fm-tools) | `taut=v0.8.0`, `kova=v1.5.0`, `carve=v0.1.0` | carve v0.1.0 released + --verify-c readiness PASS (34/34 vc01-vc34 E2E): C17 4 PROVED / 1 pre-opt UB REFUTED (37.6ms), -fwrapv contract witness (26.8ms), C++26 P2900 1 PROVED / 1 REFUTED (136.3ms); fm-tools v2.0 YAML mirrored |
| [VerifyThis (ETAPS Program Verification Competition)](https://verifythis.github.io/) | `T2-formal` | `taut + taut-lean` | 📋 Planned | `verifythis/verifythis.github.io` | `taut=v0.8.0`, `kova=v1.5.0` | Local archive: 8/8 VerifyThis loop challenges proved with 0-sorry Lean 4 export (26 VCs) |

---

## 4. High-Reach Multi-Language Arenas (Community Visibility)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Related Post Gen Benchmark — Taut](https://github.com/zupat/related_post_gen) | `submitted` | `taut (std.json + Kova)` | 🟡 Submitted (PR Open) | [PR #631](https://github.com/zupat/related_post_gen/pull/631) | `taut=v0.8.0`, `kova=v1.4.0` | verify.py PASS 5k/20k/60k (bit-exact); 3,311 proofs (726 BCE); pinned v0.8.0+v1.4.0 32.5-38.1ms / 114 KB bin (0 unsafe{}); staged kova+tautc 1.35-2.01x faster |
| [Kostya Benchmarks — Taut, Carve (C++), Gantry (Go) & Pivot (Python)](https://github.com/kostya/benchmarks) | `T2-viral` | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🔜 Queued (Next) | [kostya/benchmarks](https://github.com/kostya/benchmarks) | `taut=v0.8.0`, `kova=v1.5.0`, `carve=v0.1.0`, `gantry=v0.1.2` | 4/4 exact parity (12,164 proofs, 0 unsafe{}): Taut matmul(1500) 2.23s on kova & 2.37s on Pure-Taut tautc (7.22x vs v0.8.0 tautc, beats C clang -O3 2.73s & LLVM 2.90s!); bf 1.31s; json 766ms; plus carve v0.1.0 matmul 651ms (2.71x < Clang) & gantry v0.1.2 matmul 2.22s / base64 1.04s (1.48-1.49x < Go) |
| [Languages Benchmark (benjdd.com) — Taut, Carve, Gantry & Pivot](https://benjdd.com/languages2) | `submitted` | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🟡 Submitted (PR Open) | [PR #441](https://github.com/bddicken/languages/pull/441) | `taut=v0.8.0`, `kova=v1.4.0` | PR #441 LIVE: 8/8 upstream check-output.sh PASS (Kova & LLVM -O3, 0 unsafe{}, lint_style 0.9.0 0 violations); loops Kova 57.3ms min (within 2.9% of C, 1.44x < LLVM); fib(37) LLVM 46.9ms (ties C/C++); lev Kova 98.7ms; hello 35.7 KB |
| [Programming Language Benchmarks (hanabi1224) — Taut & Sub-Compilers](https://programming-language-benchmarks.vercel.app/) | `submitted` | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🟡 Submitted (PR Open) | [PR #512](https://github.com/hanabi1224/Programming-Language-Benchmarks/pull/512) | `taut=v0.8.0`, `kova=v1.4.0` | PR #512 LIVE: 20/20 byte-exact _out diffs PASS on Ubuntu 22.04 x86_64 (taut/kova + taut/llvm via taut-ci-env Docker, GLIBC_2.34, 0 unsafe{}); binarytrees(18) 441-475ms (2.85-3.07x < Go); mandelbrot(5000) 992ms-1.02s (2.5x < Go, strict IEEE-754); spectral-norm(4000) 458ms (< Go) |
| [Agentic Language Index — Taut](https://language-index.parkerrhunt.workers.dev/) | `T2-viral` | `taut` | 📋 Planned | `language-index.parkerrhunt.workers.dev` | `taut=v0.8.0`, `kova=v1.5.0` | 100 languages x 96 programs (runtime speed, peak RSS, token length, startup latency, AI agent coding); planned idiomatic Pure-Taut corpus |
| [kjq / Streaming JSON Query CLI Parity — Taut](https://github.com/kovalang-org/kjq) | `T2-viral` | `taut (std.encoding.json + Kova)` | 📋 Planned | [kovalang-org/kjq](https://github.com/kovalang-org/kjq) | `taut=v0.8.0`, `kova=v1.5.0` | Head-to-head streaming JSON CLI throughput (MB/s), peak RSS & binary size parity vs kjq/jq/jaq (companion Pure-Taut harness in taut-arena/benchmarks/kjq-json-cli/) |

---

## 5. Sub-Compiler & Runtime Suites (`wasmvm`, `carve` C++, `gantry` Go, `pivot` Python, `kova`)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Wasm CoreMark Leaderboard — WasmVM](https://wasm3.github.io/wasm-coremark/) | `submitted` | `wasmvm` | 🟡 Submitted (PR Open) | [PR #7](https://github.com/wasm3/wasm-coremark/pull/7) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=v0.1.0` | PR #7 LIVE (wasmvm v0.1.0 published!): CoreMark 55,127 warm / 56,094 nice 0 (beats Bun 53,666, Node 51,452, Wasmtime 50,775, Deno 46,820); 2.21 MiB CLI + 2.37 MiB libwasmvm.a (14 C-ABI exports), 3.25 MiB warm RSS, 100% Wasm 3.0 |
| [HttpArena (http-arena.com) — Gantry (Go)](https://http-arena.com/) | `T1-subcompiler` | `gantry (Go)` | 🔜 Queued (Next) | [http-arena/HttpArena](https://github.com/http-arena/HttpArena) | `taut=v0.8.0`, `kova=v1.5.0`, `gantry=v0.1.2` | gantry v0.1.2 released (6/6 clean sweep vs Go 1.27.4): untouched Go net/http + encoding/json bin 7.37 MiB (1.20x smaller than Go 8.85 MiB), 5.83 MiB live RSS (1.78x < Go 10.38 MiB), live TCP /plaintext & /json PASS |
| [Related Post Gen — Carve (C++), Gantry (Go) & Pivot (Python)](https://github.com/zupat/related_post_gen) | `T1-subcompiler` | `carve (C++) + gantry (Go) + pivot (Python)` | 🔜 Queued (Next) | [zupat/related_post_gen](https://github.com/zupat/related_post_gen) | `taut=v0.8.0`, `kova=v1.5.0`, `carve=v0.1.0`, `gantry=v0.1.2`, `pivot=pending-release` | carve v0.1.0 + gantry v0.1.2 released (bit-exact + verify.py PASS): carve 10.42ms/152.1ms/1.25s (1.33-1.36x faster than Clang 22, 68.3 KB bin); gantry 14.37ms/198.8ms/1.67s (beats Go compute/cycles/insts, 0.65 MiB bin); pivot 5k OSR 5.7x vs CPython (awaiting pivot release) |
| [Web Frameworks Benchmark — Gantry (Go) & Carve (C++)](https://web-frameworks-benchmark.vercel.app/) | `T2-subcompiler` | `gantry (Go) + carve (C++)` | 📋 Planned | [the-benchmarker/web-frameworks](https://github.com/the-benchmarker/web-frameworks) | `taut=v0.8.0`, `kova=v1.5.0`, `carve=v0.1.0`, `gantry=v0.1.2` | Native Go (Gantry v0.1.2) and C++23 (Carve v0.1.0) HTTP servers competing directly against official Go and Clang/GCC entries |
| [Wasmi Benchmarks & Sightglass — WasmVM](https://github.com/wasmi-labs/wasmi-benchmarks) | `submitted` | `wasmvm` | 🟡 Submitted (PR Open) | [PR #62](https://github.com/wasmi-labs/wasmi-benchmarks/pull/62) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=v0.1.1` | PR #62 LIVE (wasmvm v0.1.1 SHA-256-pinned): 56/56 Criterion --test PASS (28/28 JIT + 28/28 real interpreter), CoreMark JIT 36,527–37,113 (beats V8 35,333), 6/6 Rust C-ABI v101 unit tests + 0 clippy warnings, libwasmvm.a + wasmvm.h shipped across 3 platforms |
| [Python Official pyperformance Suite — Pivot](https://pyperformance.readthedocs.io/) | `T2-subcompiler` | `pivot (Python)` | 🔜 Queued (Next) | [python/pyperformance](https://github.com/python/pyperformance) | `taut=v0.8.0`, `kova=v1.5.0`, `pivot=pending-release` | pivot main (19/19 LOCKED_100, 2,529 Lean 4 thms): 10/10 sweep vs CPython 3.14.8 (nbody 54.5x, spectral 13.4x, fannkuch 9.4x, float 3.8x with compact __slots__ -53% RSS, richards 3.9x, related_post_gen 5k 5.7x, matmul_256 407.6x, deopts=0); 171/171 CPython 3.14 Lib/test PASS |
| [Go Official Sweet Benchmark Suite — Gantry](https://pkg.go.dev/golang.org/x/benchmarks/sweet) | `T2-subcompiler` | `gantry (Go)` | 🔜 Queued (Next) | [golang/benchmarks](https://github.com/golang/benchmarks) | `taut=v0.8.0`, `kova=v1.5.0`, `gantry=v0.1.2` | gantry v0.1.2 released (main: 17/17 LOCKED_100, 2,546 Lean 4 thms): 6/6 clean sweep vs Go 1.27.4 (Sweet 4/4 1.06x-1.49x, 8.1x-9.0x smaller bin; web_frameworks 50.51 vs 53.63ms, -23.3% cycles, -24.0% RSS; http_loopback 1.34x) |
| [Carve C/C++23 vs Clang/GCC Parity Suite — Carve](https://github.com/taut-lang/carve) | `T2-subcompiler` | `carve (C/C++23)` | 🔜 Queued (Next) | [taut-lang/carve](https://github.com/taut-lang/carve) | `taut=v0.8.0`, `kova=v1.5.0`, `carve=v0.1.0` | carve v0.1.0 released (main: 25/25 LOCKED_100, 2,253 Lean 4 thms, 468 pins): beats Clang 21 & 22.1.8 -O3 across 1.37x geomean + bench_mdspan_2d3d (15.98 vs 22.27/27.52ms), 4-TU parallel -j <N> 2.91-6.05x faster than Clangs, 0 unsafe{}, 281/281 E2E |
| [Convex 10k-Todo Wasm32 Community Benchmark — Taut + Kova](https://github.com/taut-lang/taut-arena/tree/main/benchmarks/convex-todo-wasm) | `T2-subcompiler` | `taut + kova (wasm32) + wasmvm` | 📋 Planned | [taut-lang/taut-arena](https://github.com/taut-lang/taut-arena) | `taut=v0.8.0`, `kova=v1.5.0`, `wasmvm=v0.1.2` | 435/435 PASS, 48 L0 proofs, 1,831 B .wasm (9.17x < Rust), 29.8 us view (3.08x via Relooper), #1 build 19.4 ms (34x < Blood) |

---

## 6. Archived / Closed Leaderboards (Excluded)

| Upstream Repository | Archived Date | Reason Excluded |
|---|---|---|
| [`TechEmpower/FrameworkBenchmarks`](https://github.com/TechEmpower/FrameworkBenchmarks) | `2026-03-24` | Repository officially archived on GitHub; superseded in our queue by http-arena/HttpArena and the-benchmarker/web-frameworks. |
| [`gunnarmorling/1brc`](https://github.com/gunnarmorling/1brc) | `2025-01-01` | Challenge officially closed and archived; original rules were Java-only. |
| [`mariomka/regex-benchmark`](https://github.com/mariomka/regex-benchmark) | `2024-04-12` | Repository archived on GitHub; no longer accepting new language PRs. |

---

## Local Verification & Upstream Monitoring (100% Pure Taut)

```bash
# Verify & test the Pure-Taut tooling itself
taut fmt --check tools/leaderboards
taut check tools/leaderboards/main.taut
taut test --backend kova tools/leaderboards/leaderboards_test.taut

# Build and run registry validation, README sync, and live upstream PR monitor
taut build --backend kova tools/leaderboards/main.taut -o build/taut-leaderboards
./build/taut-leaderboards validate
./build/taut-leaderboards sync-readme --check
./build/taut-leaderboards drift-check --dry-run
./build/taut-leaderboards monitor
```

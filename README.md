# `taut-leaderboards` — External Public Leaderboard Operations & CI Tracker

> Auto-generated from [`registry/boards.json`](registry/boards.json) by the **100% Pure-Taut** CLI (`tools/leaderboards/`). Do not edit tables manually.

Central public operations hub managing **Taut** (`taut`, `kova`, `taut-lean`) and sub-compiler/runtime (**C++ `carve`**, **Python `pivot`**, **Go `gantry`**, **Wasm 3.0 `wasmvm`**) submissions across external public leaderboards under strict **`D-84` Zero-Benchmark-Hack** rules.

- **Live GitHub Pages Portal**: [`https://taut-lang.github.io/taut-leaderboards/`](https://taut-lang.github.io/taut-leaderboards/) (auto-built from `registry/boards.json` by `tools/leaderboards/pages_render.taut` via [`pages.yml`](.github/workflows/pages.yml)).
- **100% Pure-Taut Dogfooding (`0` Python)**: Registry schema validation, `README.md` sync, GitHub Pages HTML generation, public/private firewall checks, and daily GitHub API upstream monitoring all run as formally verified Pure-Taut code compiled by `taut v0.8.0` + `kova v1.4.0`.
- **Companion R&D Arena**: [`taut-lang/taut-arena`](https://github.com/taut-lang/taut-arena) ([Live Pages Dashboard](https://taut-lang.github.io/taut-arena/) — 12-Language Peer Arena & `taut_net` vs `cleverNet` HTTP/TLS/QUIC Race).
- **Automated CI Governance** (`ubuntu-latest` only):
  - [`ci.yml`](.github/workflows/ci.yml): runs `taut fmt --check`, `taut check`, `taut test --backend kova`, builds `taut-leaderboards`, validates [`registry/boards.json`](registry/boards.json) + mirrors + firewall, and checks `README.md` sync on every push/PR.
  - [`monitor.yml`](.github/workflows/monitor.yml): daily GitHub API audit verifying upstream PR review status, upstream CI checks, repo archival status, and new `taut-lang/*` release drift.

## Live Portfolio Summary (2026-12-26)

- **Total Tracked Boards**: **19** (`submitted/merged`: **2**, `queued (PR-ready)`: **14**, `planned`: **3**)
- **Balanced Coverage Across All 4 Strategic Directions & All Sub-Compilers**:
  - **Systems & Web**: `2` boards (`taut`)
  - **Formal Verification**: `4` boards (`taut-lean`, `taut`, `carve verify-c`)
  - **Multi-Language / Community Reach**: `4` boards (`taut`, `carve`, `gantry`, `pivot`)
  - **Sub-Compilers & Runtimes**: `9` boards (`wasmvm`, `carve` C++, `gantry` Go, `pivot` Python, `kova` Wasm32)

---

## 1. Live Submitted Leaderboards

| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [HttpArena (http-arena.com) — Taut](https://http-arena.com/) | Systems & Web | `taut (std.net.http)` | 🟡 Submitted (PR Open) | [PR #2175](https://github.com/http-arena/HttpArena/pull/2175) | `taut=v0.8.0` | Http11Probe 170/170 (222/222 0 fail); Docker 16-core gcannon 2.15M baseline / 23.24M req/s pipelined-16 (+9.9% vs Blood v0.0.22) |
| [Lean Kernel Arena (arena.lean-lang.org) — taut-lean](https://arena.lean-lang.org/) | Formal Verification | `taut-lean` | 🟡 Submitted (PR Open) | [PR #598](https://github.com/leanprover/lean-kernel-arena/pull/598) | `taut=v0.8.0`, `kova=v1.4.0`, `taut-lean=32a0cbb5f2` | 56/56 bugs/ rejected (0 false accepts); Export 3.1.0 & 3.2.0; Std 8T 8.41s / 925MB RSS (8.21x vs leanchecker, 3.55x vs con-ron) |

---

## 2. Immediate T1 Submission Queue (Next 3 PRs)

| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Web Frameworks Benchmark (the-benchmarker) — Taut](https://web-frameworks-benchmark.vercel.app/) | Systems & Web | `taut (std.net.http / taut-web)` | 🔜 Queued (Next) | [the-benchmarker/web-frameworks](https://github.com/the-benchmarker/web-frameworks) | `taut=v0.8.0`, `kova=v1.4.0` | V2 6-route conformance 246/246 PASS (Kova & LLVM -O3); 4,543 proofs (1,098 BCE); 205 KB bin; Docker live 6/6 routes verified (110.6 MiB) |
| [Wasm CoreMark Leaderboard — WasmVM](https://wasm3.github.io/wasm-coremark/) | Sub-Compilers & Runtimes | `wasmvm` | 🔜 Queued (Next) | [wasm3/wasm-coremark](https://github.com/wasm3/wasm-coremark) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=pending-release` | CoreMark 55,127 warm / 55,074 cold (56,094 nice 0; beats Bun 53,666, Node V8 51,452, Wasmtime 50,775, Deno 46,820); 2.21 MiB CLI, 3.25 MiB warm RSS, 18,792 proofs, 100% Wasm 3.0 |
| [Related Post Gen Benchmark — Taut](https://github.com/zupat/related_post_gen) | Multi-Language / Community Reach | `taut (std.json + Kova)` | 🔜 Queued (Next) | [zupat/related_post_gen](https://github.com/zupat/related_post_gen) | `taut=v0.8.0`, `kova=v1.4.0` | verify.py PASS 5k/20k/60k (bit-exact Kova==LLVM); 3,311 proofs (726 BCE); Kova -O3 36.6ms/453ms/4.04s (1.58-4.54x < LLVM), 111 KB bin, 135 MiB RSS |

---

## 3. Formal Verification Arenas (Core Differentiation)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Lean Kernel Arena (arena.lean-lang.org) — taut-lean](https://arena.lean-lang.org/) | `submitted` | `taut-lean` | 🟡 Submitted (PR Open) | [PR #598](https://github.com/leanprover/lean-kernel-arena/pull/598) | `taut=v0.8.0`, `kova=v1.4.0`, `taut-lean=32a0cbb5f2` | 56/56 bugs/ rejected (0 false accepts); Export 3.1.0 & 3.2.0; Std 8T 8.41s / 925MB RSS (8.21x vs leanchecker, 3.55x vs con-ron) |
| [Vericoding Benchmark (AI Formal Code Synthesis)](https://github.com/Beneficial-AI-Foundation/vericoding) | `T1-formal` | `taut + taut skill` | 🔜 Queued (Next) | [Beneficial-AI-Foundation/vericoding](https://github.com/Beneficial-AI-Foundation/vericoding) | `taut=v0.8.0`, `kova=v1.4.0` | 24/24 golden specs PASS (388 proofs: 268 L0 + 120 L1-Z3, 39 BCE, 60 ovf-free, 0 unsafe{}); 43 ms median wall (1.42 s total); 7/7 anti-cheat attacks rejected fail-closed; 100% Pure-Taut harness |
| [SV-COMP 2027 (Software Verification Competition) — Carve](https://sv-comp.sosy-lab.org/) | `T1-formal` | `carve (C/C++ verify-c) + taut` | 🔜 Queued (Next) | [sosy-lab/benchmarking/fm-tools](https://gitlab.com/sosy-lab/benchmarking/fm-tools) | `taut=v0.8.0`, `carve=pending-release` | carve --verify-c readiness PASS: C17 4 PROVED / 1 pre-opt UB REFUTED (37.6ms), -fwrapv contract witness (26.8ms), C++26 P2900 1 PROVED / 1 REFUTED (136.3ms); fm-tools v2.0 YAML mirrored |
| [VerifyThis (ETAPS Program Verification Competition)](https://verifythis.github.io/) | `T2-formal` | `taut + taut-lean` | 📋 Planned | `verifythis/verifythis.github.io` | `taut=v0.8.0` | Local archive: 8/8 VerifyThis loop challenges proved with 0-sorry Lean 4 export (26 VCs) |

---

## 4. High-Reach Multi-Language Arenas (Community Visibility)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Related Post Gen Benchmark — Taut](https://github.com/zupat/related_post_gen) | `T1` | `taut (std.json + Kova)` | 🔜 Queued (Next) | [zupat/related_post_gen](https://github.com/zupat/related_post_gen) | `taut=v0.8.0`, `kova=v1.4.0` | verify.py PASS 5k/20k/60k (bit-exact Kova==LLVM); 3,311 proofs (726 BCE); Kova -O3 36.6ms/453ms/4.04s (1.58-4.54x < LLVM), 111 KB bin, 135 MiB RSS |
| [Kostya Benchmarks — Taut, Carve (C++), Gantry (Go) & Pivot (Python)](https://github.com/kostya/benchmarks) | `T2-viral` | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🔜 Queued (Next) | [kostya/benchmarks](https://github.com/kostya/benchmarks) | `taut=v0.8.0`, `kova=v1.4.0` | 4/4 exact parity (base64, matmul, brainfuck, json; 12,164 proofs, 0 unsafe{}); matmul(1500) 2.90s LLVM / 3.03s Kova (within 6.2% of C); bf(bench.b) Kova 1.77s (1.46x < LLVM); json 524k 665ms |
| [Languages Benchmark (benjdd.com) — Taut, Carve, Gantry & Pivot](https://benjdd.com/languages2) | `T2-viral` | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🔜 Queued (Next) | [bddicken/languages](https://github.com/bddicken/languages) | `taut=v0.8.0`, `kova=v1.4.0` | 4/4 upstream check-output.sh PASS (9,366 proofs, 0 unsafe{}); loops Kova 57.3ms min (within 2.9% of C, 1.44x < LLVM); fib(37) LLVM 46.9ms (ties C/C++); lev Kova 98.7ms; hello 35.7 KB |
| [Programming Language Benchmarks (hanabi1224) — Taut & Sub-Compilers](https://programming-language-benchmarks.vercel.app/) | `T2-viral` | `taut + carve (C++) + gantry (Go) + pivot (Python)` | 🔜 Queued (Next) | [hanabi1224/Programming-Language-Benchmarks](https://github.com/hanabi1224/Programming-Language-Benchmarks) | `taut=v0.8.0`, `kova=v1.4.0` | 10/10 byte-exact _out diffs PASS (10,348 proofs, 0 unsafe{}); binarytrees(18) Kova 475ms (2.85x < Go, 1.48x < LLVM); spectral-norm(4000) Kova 458ms (< LLVM & Go); mandelbrot(5000) 1.36s (1.87x < Go, strict IEEE-754); 54-74 KB bins |

---

## 5. Sub-Compiler & Runtime Suites (`wasmvm`, `carve` C++, `gantry` Go, `pivot` Python, `kova`)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Wasm CoreMark Leaderboard — WasmVM](https://wasm3.github.io/wasm-coremark/) | `T1` | `wasmvm` | 🔜 Queued (Next) | [wasm3/wasm-coremark](https://github.com/wasm3/wasm-coremark) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=pending-release` | CoreMark 55,127 warm / 55,074 cold (56,094 nice 0; beats Bun 53,666, Node V8 51,452, Wasmtime 50,775, Deno 46,820); 2.21 MiB CLI, 3.25 MiB warm RSS, 18,792 proofs, 100% Wasm 3.0 |
| [HttpArena (http-arena.com) — Gantry (Go)](https://http-arena.com/) | `T1-subcompiler` | `gantry (Go)` | 🔜 Queued (Next) | [http-arena/HttpArena](https://github.com/http-arena/HttpArena) | `taut=v0.8.0`, `kova=v1.4.0`, `gantry=pending-release` | Untouched Go net/http + encoding/json compiled via Gantry (--opt O3): live TCP /plaintext & /json PASS, 5.75 MiB RSS (1.81x < Go 10.38 MiB); blocked on pinned gantry release & net/http DCE |
| [Related Post Gen — Carve (C++), Gantry (Go) & Pivot (Python)](https://github.com/zupat/related_post_gen) | `T1-subcompiler` | `carve (C++) + gantry (Go) + pivot (Python)` | 🔜 Queued (Next) | [zupat/related_post_gen](https://github.com/zupat/related_post_gen) | `taut=v0.8.0`, `kova=v1.4.0`, `carve=pending-release`, `gantry=pending-release`, `pivot=pending-release` | All 3 sub-compilers verify.py PASS + bit-exact JSON on 5k: Gantry 22.68ms (1.10x Go, 1.23 MiB bin = 2.99x < Go), Carve 22.76ms (1.69x Clang, 21.81 MiB @ 20k), Pivot 33.1s (VM fallback gap logged) |
| [Web Frameworks Benchmark — Gantry (Go) & Carve (C++)](https://web-frameworks-benchmark.vercel.app/) | `T2-subcompiler` | `gantry (Go) + carve (C++)` | 📋 Planned | [the-benchmarker/web-frameworks](https://github.com/the-benchmarker/web-frameworks) | `carve=main`, `gantry=main` | Native Go (Gantry) and C++23 (Carve) HTTP servers competing directly against official Go and Clang/GCC entries |
| [Wasmi Benchmarks & Sightglass — WasmVM](https://github.com/wasmi-labs/wasmi-benchmarks) | `T2-subcompiler` | `wasmvm` | 🔜 Queued (Next) | [wasmi-labs/wasmi-benchmarks](https://github.com/wasmi-labs/wasmi-benchmarks) | `taut=v0.8.0`, `kova=v1.4.0`, `wasmvm=pending-release` | 9/9 exact parity across 6 runtimes; 9/9 cold CLI sweep vs Wasmtime 48.0.1 (1.08-1.78x faster, 2.86-3.42 MiB RSS = 3.7-4.2x < WT, 2.20 MiB bin = 21x < WT); fibonacci-tail T2 0.552ms (14.7x < Bun, 1.20x < Node/Deno) |
| [Python Official pyperformance Suite — Pivot](https://pyperformance.readthedocs.io/) | `T2-subcompiler` | `pivot (Python)` | 🔜 Queued (Next) | [python/pyperformance](https://github.com/python/pyperformance) | `taut=v0.8.0`, `kova=v1.4.0`, `pivot=pending-release` | 8/8 exact parity vs CPython 3.14.8 & 3.14t (5 pyperformance + related_post_gen + 2 numeric): 0-annot Tier-2 JIT 437.0x on matmul_256 (1.49ms) & 84.4x on nbody_loop (1.94ms); 2.3-3.0x lower RSS on 4/5 pyperformance; VM fallback gap logged honestly |
| [Go Official Sweet Benchmark Suite — Gantry](https://pkg.go.dev/golang.org/x/benchmarks/sweet) | `T2-subcompiler` | `gantry (Go)` | 🔜 Queued (Next) | [golang/benchmarks](https://github.com/golang/benchmarks) | `taut=v0.8.0`, `kova=v1.4.0`, `gantry=pending-release` | 5/5 byte-exact vs Go 1.27.4 (related_post_gen 5k/20k/60k, base64, matmul, bf, http_arena): 3.0-7.0x smaller bins (348 KiB-1.23 MiB), 1.2-2.0x lower RSS on 4/5, related_5k compute 22.68ms (1.10x Go), bf 1.12s (1.30x); Sweet readiness JSON + honest gaps |
| [Carve C/C++23 vs Clang/GCC Parity Suite — Carve](https://github.com/taut-lang/carve) | `T2-subcompiler` | `carve (C/C++23)` | 🔜 Queued (Next) | [taut-lang/carve](https://github.com/taut-lang/carve) | `taut=v0.8.0`, `kova=v1.4.0`, `carve=pending-release` | 4/4 C++23 -stdlib=libc++ -O3 bit-exact vs Clang 22.1.8: brainfuck 1.12s (beats Clang 1.14s by 1.02x!), matmul 2.32s (1.22x), base64 866ms (1.28x), related_post_gen 5k/20k/60k verify.py PASS (22.76ms @ 5k); + SV-COMP --verify-c |
| [Convex 10k-Todo Wasm32 Community Benchmark — Taut + Kova](https://github.com/taut-lang/taut-arena/tree/main/benchmarks/convex-todo-wasm) | `T2-subcompiler` | `taut + kova (wasm32)` | 📋 Planned | [taut-lang/taut-arena](https://github.com/taut-lang/taut-arena) | `taut=v0.8.0`, `kova=v1.4.0` | 435/435 PASS, 48 L0 proofs, 3.10 KB .wasm (5.29x < Rust, 1.55x < Blood), #1 build 19.4 ms (34x < Blood) |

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

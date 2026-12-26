# `taut-leaderboards` — External Public Leaderboard Operations & CI Tracker

> Auto-generated from [`registry/boards.json`](registry/boards.json) via `scripts/sync_readme.py`. Do not edit tables manually.

Central public operations hub managing **Taut** ecosystem submissions across external public benchmarks, formal-verification competitions, high-reach multi-language arenas, and sub-compiler suites under strict **`D-84` Zero-Benchmark-Hack** rules.

- **Companion R&D Repository**: [`taut-lang/taut-arena`](https://github.com/taut-lang/taut-arena) (internal frontier radar, peer baselines, and local benchmark harnesses).
- **Automated CI Governance** (`ubuntu-latest` only):
  - [`ci.yml`](.github/workflows/ci.yml): validates [`registry/boards.json`](registry/boards.json) schema, mirrored entry syntax & version pins, public/private firewall, and `README.md` sync on every push/PR.
  - [`monitor.yml`](.github/workflows/monitor.yml): daily GitHub API audit verifying upstream PR review status, upstream CI checks, repo archival status, and new `taut-lang/*` release drift.

## Live Portfolio Summary (2026-12-26)

- **Total Tracked Boards**: **15** (`submitted/merged`: **2**, `queued (T1 next)`: **3**, `planned`: **10**)
- **Balanced Coverage Across All 4 Strategic Directions**:
  - **Systems & Web**: `2` boards
  - **Formal Verification**: `4` boards
  - **Multi-Language / Community Reach**: `4` boards
  - **Sub-Compilers & Runtimes**: `5` boards

---

## 1. Live Submitted Leaderboards

| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [HttpArena (http-arena.com)](https://http-arena.com/) | Systems & Web | `taut (std.net.http)` | 🟡 Submitted (PR Open) | [PR #2175](https://github.com/http-arena/HttpArena/pull/2175) | `taut=v0.8.0` | Http11Probe 170/170 (222/222 0 fail); Docker 16-core gcannon 2.15M baseline / 23.24M req/s pipelined-16 (+9.9% vs Blood v0.0.22) |
| [Lean Kernel Arena (arena.lean-lang.org)](https://arena.lean-lang.org/) | Formal Verification | `taut-lean` | 🟡 Submitted (PR Open) | [PR #598](https://github.com/leanprover/lean-kernel-arena/pull/598) | `taut-lean=32a0cbb5f2`, `taut=v0.8.0`, `kova=v1.4.0` | 56/56 bugs/ rejected (0 false accepts); Export 3.1.0 & 3.2.0; Std 8T 8.41s / 925MB RSS (8.21x vs leanchecker, 3.55x vs con-ron) |

---

## 2. Immediate T1 Submission Queue (Next 3 PRs)

| Board | Direction | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Web Frameworks Benchmark (the-benchmarker)](https://web-frameworks-benchmark.vercel.app/) | Systems & Web | `taut (std.net.http / taut-web)` | 🔜 Queued (Next) | [the-benchmarker/web-frameworks](https://github.com/the-benchmarker/web-frameworks) | `taut=v0.8.0` | Target: top-tier req/s & p99 latency reusing verified Pure-Taut HTTP/1.1 sharded epoll engine (23.24M pipelined-16 local) |
| [Wasm CoreMark & Wasmi Benchmarks](https://wasm3.github.io/wasm-coremark/) | Sub-Compilers & Runtimes | `wasmvm` | 🔜 Queued (Next) | [wasm3/wasm-coremark](https://github.com/wasm3/wasm-coremark) | `wasmvm=pending-release` | CoreMark 56,094 iter/s (beats Wasmtime 50,228, Node V8 52,150, Bun JSC 54,634), 2.67 MiB binary, 82,374/82,374 (100%) Wasm 3.0 |
| [Related Post Gen Multi-Language Benchmark](https://github.com/zupat/related_post_gen) | Multi-Language / Community Reach | `taut (std.json + Kova)` | 🔜 Queued (Next) | [zupat/related_post_gen](https://github.com/zupat/related_post_gen) | `taut=v0.8.0`, `kova=v1.4.0` | Target: top-tier 5k/20k/60k post JSON + inverted-index Top-5 ranking via verified zero-copy std.json & formal BCE |

---

## 3. Formal Verification Arenas (Core Differentiation)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Lean Kernel Arena (arena.lean-lang.org)](https://arena.lean-lang.org/) | `submitted` | `taut-lean` | 🟡 Submitted (PR Open) | [PR #598](https://github.com/leanprover/lean-kernel-arena/pull/598) | `taut-lean=32a0cbb5f2`, `taut=v0.8.0`, `kova=v1.4.0` | 56/56 bugs/ rejected (0 false accepts); Export 3.1.0 & 3.2.0; Std 8T 8.41s / 925MB RSS (8.21x vs leanchecker, 3.55x vs con-ron) |
| [Vericoding Benchmark (AI Formal Code Synthesis)](https://github.com/Beneficial-AI-Foundation/vericoding) | `T1-formal` | `taut + taut skill` | 📋 Planned | [Beneficial-AI-Foundation/vericoding](https://github.com/Beneficial-AI-Foundation/vericoding) | `taut=v0.8.0` | Goal: add Taut language track alongside Dafny/Verus/Lean on 12,504-spec corpus demonstrating high first-shot formal verification pass rate |
| [SV-COMP 2027 (International Competition on Software Verification)](https://sv-comp.sosy-lab.org/) | `T1-formal` | `carve (verify-c) + taut` | 📋 Planned | [sosy-lab/benchmarking/fm-tools](https://gitlab.com/sosy-lab/benchmarking/fm-tools) | `taut=v0.8.0` | Local official sv-benchmarks evaluator: 2,027 tasks scanned, +254 score, 100.00% precision (0 WrongTrue, 0 WrongFalse) |
| [VerifyThis (ETAPS Program Verification Competition)](https://verifythis.github.io/) | `T2-formal` | `taut + taut-lean` | 📋 Planned | `verifythis/verifythis.github.io` | `taut=v0.8.0` | Local archive: 8/8 VerifyThis loop challenges proved with 0-sorry Lean 4 export (26 VCs) |

---

## 4. High-Reach Multi-Language Arenas (Community Visibility)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Related Post Gen Multi-Language Benchmark](https://github.com/zupat/related_post_gen) | `T1` | `taut (std.json + Kova)` | 🔜 Queued (Next) | [zupat/related_post_gen](https://github.com/zupat/related_post_gen) | `taut=v0.8.0`, `kova=v1.4.0` | Target: top-tier 5k/20k/60k post JSON + inverted-index Top-5 ranking via verified zero-copy std.json & formal BCE |
| [Kostya Benchmarks (Cross-Language Compute)](https://github.com/kostya/benchmarks) | `T2-viral` | `taut + kova` | 📋 Planned | [kostya/benchmarks](https://github.com/kostya/benchmarks) | `taut=v0.8.0`, `kova=v1.4.0` | Target: C/Rust-parity throughput across Base64, JSON, Matmul, Brainfuck, Havlak with 0 unsafe{} & formal BCE |
| [Languages Benchmark (bddicken / benjdd.com)](https://benjdd.com/languages2) | `T2-viral` | `taut + kova` | 📋 Planned | [bddicken/languages](https://github.com/bddicken/languages) | `taut=v0.8.0`, `kova=v1.4.0` | Target: Loops, Fibonacci, Levenshtein parity with C/Zig/Rust + zero bounds-check overhead |
| [Programming Language Benchmarks (hanabi1224)](https://programming-language-benchmarks.vercel.app/) | `T2-viral` | `taut + kova` | 📋 Planned | [hanabi1224/Programming-Language-Benchmarks](https://github.com/hanabi1224/Programming-Language-Benchmarks) | `taut=v0.8.0`, `kova=v1.4.0` | Modern CI-automated Benchmarks Game successor with memory & runtime charts |

---

## 5. Sub-Compiler & Runtime Suites (`wasmvm`, `pivot`, `gantry`, `carve`, `kova`)

| Board | Tier | Taut Project | Status | Upstream / PR | Pinned | Headline Evidence |
|---|---|---|---|---|---|---|
| [Wasm CoreMark & Wasmi Benchmarks](https://wasm3.github.io/wasm-coremark/) | `T1` | `wasmvm` | 🔜 Queued (Next) | [wasm3/wasm-coremark](https://github.com/wasm3/wasm-coremark) | `wasmvm=pending-release` | CoreMark 56,094 iter/s (beats Wasmtime 50,228, Node V8 52,150, Bun JSC 54,634), 2.67 MiB binary, 82,374/82,374 (100%) Wasm 3.0 |
| [Python Official pyperformance Suite](https://pyperformance.readthedocs.io/) | `T2-subcompiler` | `pivot` | 📋 Planned | [python/pyperformance](https://github.com/python/pyperformance) | `pivot=main` | Strict-IEEE-754 verified Python engine (244 zero-sorry Lean 4 theorems) benchmarked against CPython 3.14t / PyPy |
| [Go Official Sweet & Benchmark Suite](https://pkg.go.dev/golang.org/x/benchmarks/sweet) | `T2-subcompiler` | `gantry` | 📋 Planned | [golang/benchmarks](https://github.com/golang/benchmarks) | `gantry=main` | Wins 14/19 vs Go 1.27, #1 stripped binary size (36-246 KB), 179/179 stdlib, 2,485/2,509 $GOROOT/test |
| [Carve C/C++23 vs Clang/GCC Parity Suite](https://github.com/taut-lang/carve) | `T2-subcompiler` | `carve` | 📋 Planned | [taut-lang/carve](https://github.com/taut-lang/carve) | `carve=main` | 109/109 upstream LLVM libc++ headers, 288 g++.dg, 312 c-torture -O2, 60/60 CFuzz, 1.53-5.10x faster compile than Clang 21 |
| [Convex 10k-Todo Wasm32 Community Benchmark](https://github.com/taut-lang/taut-arena/tree/main/benchmarks/convex-todo-wasm) | `T2-subcompiler` | `taut + kova (wasm32)` | 📋 Planned | [taut-lang/taut-arena](https://github.com/taut-lang/taut-arena) | `taut=v0.8.0`, `kova=v1.4.0` | 435/435 PASS, 48 L0 proofs, 3.10 KB .wasm (5.29x < Rust, 1.55x < Blood), #1 build 19.4 ms (34x < Blood) |

---

## 6. Archived / Closed Leaderboards (Excluded)

| Upstream Repository | Archived Date | Reason Excluded |
|---|---|---|
| [`TechEmpower/FrameworkBenchmarks`](https://github.com/TechEmpower/FrameworkBenchmarks) | `2026-03-24` | Repository officially archived on GitHub; superseded in our queue by http-arena/HttpArena and the-benchmarker/web-frameworks. |
| [`gunnarmorling/1brc`](https://github.com/gunnarmorling/1brc) | `2025-01-01` | Challenge officially closed and archived; original rules were Java-only. |
| [`mariomka/regex-benchmark`](https://github.com/mariomka/regex-benchmark) | `2024-04-12` | Repository archived on GitHub; no longer accepting new language PRs. |

---

## Local Verification & Upstream Monitoring

```bash
# Validate registry schema, entry mirrors, pinned versions, and firewall
python3 scripts/validate_registry.py

# Verify README.md is synced with registry/boards.json
python3 scripts/sync_readme.py --check

# Audit live upstream PRs, repo archival status, and taut-lang release drift
python3 scripts/monitor_upstream.py
```

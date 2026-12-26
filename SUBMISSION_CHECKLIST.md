# Upstream Submission Readiness Checklist (Waves 1–4)

> Audited read-only against live upstream `HEAD` commits on **2026-12-26**. Zero external PRs are opened automatically by CI; each pack below is verified ready for one-shot upstream PR submission once authorized (or release-pinned where noted).

---

## Live Submitted PRs (Monitored Daily via `drift-check`)

| Board | Upstream PR | Status (2026-12-26) | Pinned Versions | Action Needed |
|---|---|---|---|---|
| **HttpArena** | [`http-arena/HttpArena#2175`](https://github.com/http-arena/HttpArena/pull/2175) | `OPEN`, `mergeable=true`, upstream CI green | `taut=v0.8.0` | Awaiting maintainer merge (`drift-check` auto-alerts on merge/conflict/review) |
| **Lean Kernel Arena** | [`leanprover/lean-kernel-arena#598`](https://github.com/leanprover/lean-kernel-arena/pull/598) | `OPEN`, `mergeable=true`, `@nomeata` review addressed | `taut=v0.8.0`, `kova=v1.4.0`, `taut-lean=32a0cbb5f2` | Awaiting maintainer CI approval (`drift-check` auto-alerts on merge/review) |

---

## Wave-1 & Wave-2 Upstream Readiness Audit

### 1. `the-benchmarker/web-frameworks` (`entries/web-frameworks/`) — READY FOR ONE-SHOT PR

- **Upstream `HEAD` Audited**: `develop@c1703b0b9e7a` (`2026-12-25`, `archived=false`, `7,102` stars).
- **Contract Alignment Check (`CONTRIBUTING.md` + `SCENARIO.md`)**:
  - V2 six-route contract is the **mandatory default** (`specs: v1` submissions are rejected); omitting `specs` selects V2 automatically. Our `entries/web-frameworks/config.yaml` omits `specs: v1` and implements all 6 V2 routes (`GET /`, `POST /user`, `GET /user/{id}`, `GET /serialization`, `POST /deserialization`, `POST /upload`) with RFC 9110 `Date` header, zero compression, zero logging, and `246/246` V2 spec conformance PASS.
  - Note from `CONTRIBUTING.md`: add top-level `reviewers: [cpunion]` in `taut/config.yaml` when opening the PR targeting `develop` so Renovate pin-sync PRs route to the Taut maintainer, and run `bundle exec rake config` + `make -f taut/std-http/.Makefile test` in the upstream fork before pushing.
- **Exact One-Shot Upstream PR Steps**:
  ```bash
  gh repo fork the-benchmarker/web-frameworks --clone --remote
  cd web-frameworks && git checkout -b feat/add-taut-std-http origin/develop
  mkdir -p taut/std-http
  # Map entries/web-frameworks/{config.yaml,Dockerfile,taut.toml,main.taut} -> taut/ + taut/std-http/
  bundle exec rake config
  make -f taut/std-http/.Makefile test
  ```

### 2. `zupat/related_post_gen` (`entries/related-post-gen/`) — READY FOR ONE-SHOT PR

- **Upstream `HEAD` Audited**: `main@03892b352cf8` (`2026-12-25`, `archived=false`, `500` stars).
- **Upstream Changes Noted (2026-12-25)**:
  - Recent language addition PR [`#628` (`add-osprey`, commit `a67e7c46`)](https://github.com/zupat/related_post_gen/commit/a67e7c46) touches **6 files**: `<lang>/...`, `dockerfiles/<lang>.Dockerfile`, `run.sh`, `docker_run.sh`, `.gitignore`, and `AGENT.md`. Remember to wire `taut` into **`docker_run.sh`** in addition to `run.sh` and `dockerfiles/taut.Dockerfile`!
  - Recent PR [`#630` (`kova-remove-specialization`, commit `03892b35`)](https://github.com/zupat/related_post_gen/commit/03892b35) is an unrelated language named Kova and reaffirmed upstream's strict rule banning hardcoded 4/5-tag specialization. Our Pure-Taut entry (`entries/related-post-gen/main.taut`) already has **zero tag-count specialization** (`100+` arbitrary UTF-8 tags supported, `0 unsafe{}`, `3,311` proofs, `verify.py` PASS on `5k`/`20k`/`60k`).
- **Exact One-Shot Upstream PR Steps**:
  ```bash
  gh repo fork zupat/related_post_gen --clone --remote
  cd related_post_gen && git checkout -b feat/add-taut origin/main
  mkdir -p taut
  cp <taut-leaderboards>/entries/related-post-gen/{main.taut,taut.toml} taut/
  cp <taut-leaderboards>/entries/related-post-gen/Dockerfile dockerfiles/taut.Dockerfile
  # Register run_taut in run.sh and taut in docker_run.sh, then verify:
  ./run.sh taut && python3 verify.py related_posts_taut.json
  ```

### 3. `Beneficial-AI-Foundation/vericoding` (`entries/vericoding/`) — READY FOR ONE-SHOT PR

- **Upstream `HEAD` Audited**: `main@b265a3b2bce3` (`2026-06-05`, `archived=false`, `35` stars).
- **Contract Alignment Check (`config/language_config.toml` + open PR `#320`)**:
  - Upstream `config/language_config.toml` defines `[dafny]`, `[lean]`, `[verus]` sections with `name`, `file_extension`, `tool_path_env`, `default_tool_path`, `prompts_file`, `verify_command`, `compile_check_command`, `code_block_patterns`, `keywords`, and `spec_patterns`. Our `entries/vericoding/config/language_config.taut.toml` matches this schema 1:1.
  - Open PR `#320` ("Add a SPARK / GNATprove language track") confirms active upstream acceptance of new formal-verification language tracks alongside Dafny/Verus/Lean.
  - All 24 golden Pure-Taut tasks verify (`388` proofs, `0` spec-sufficiency warnings) and `7/7` adversarial anti-cheat bypasses are rejected fail-closed.
- **Exact One-Shot Upstream PR Steps**:
  ```bash
  gh repo fork Beneficial-AI-Foundation/vericoding --clone --remote
  cd vericoding && git checkout -b feat/add-taut-track origin/main
  # Append entries/vericoding/config/language_config.taut.toml into config/language_config.toml
  # Copy entries/vericoding/config/prompts.yaml -> src/taut/prompts.yaml
  # Copy entries/vericoding/problems/{manifest.json,specs/,solutions/} -> benchmarks/taut/
  # Re-verify locally via Pure-Taut evaluator before pushing:
  taut test --backend kova entries/vericoding/harness/harness_test.taut
  ```

### 4. `wasm3/wasm-coremark` (`entries/wasm-coremark/`) — BLOCKED ONLY ON PINNED `wasmvm` RELEASE TAG

- **Upstream `HEAD` Audited**: `main@3935b1b42ffb` (`2026-09-01`, `archived=false`, `48` stars, 0 conflicting open PRs).
- **Release Gate**: `taut-lang/wasmvm` currently has no published GitHub Release (`pending-release`). Once `taut-lang/wasmvm` tags its multi-platform release, `drift-check` will automatically emit `PIN_RELEASE_AVAILABLE`, after which we pin the release SHA-256 in `entries/wasm-coremark/Dockerfile` and open the upstream PR.

---

## Wave-3 Community Multi-Language Packs (PR-Ready)

| Board | Upstream `HEAD` Audited | Entry Pack | Ready Status |
|---|---|---|---|
| **`bddicken/languages`** | `main@48fce55` (`archived=false`) | `entries/bddicken-languages/` | READY (`loops`, `fibonacci`, `levenshtein`, `hello-world` — 4/4 `check-output.sh` PASS on Kova & LLVM `-O3`, `0 unsafe{}`) |
| **`hanabi1224/Programming-Language-Benchmarks`** | `main@ad18b20` (`archived=false`) | `entries/pl-benchmarks/` | READY (`spectral-norm`, `nbody`, `binarytrees`, `mandelbrot` — 10/10 byte-exact `_out` diffs PASS on Kova & LLVM `-O3`, `0 unsafe{}`) |
| **`kostya/benchmarks`** | `master@83852b2` (`archived=false`) | `entries/kostya-benchmarks/` | READY (`base64`, `matmul`, `brainfuck`, `json` — 4/4 exact upstream parity & checksums PASS on Kova & LLVM `-O3`, `0 unsafe{}`) |

---

## Wave-4 Sub-Compiler & Runtime Packs (`carve`, `gantry`, `pivot`, `wasmvm`)

All four Wave-4 packs below were built fresh from their current `main` HEADs, measured sequentially on the same Apple M4 Max host under `D-84` Zero-Benchmark-Hack rules, and verified end-to-end for bit-exact output parity against host baselines (`Clang 22.1.8`, `Go 1.27.4`, `CPython 3.14.8 / 3.14.7t`, `Wasmtime 48.0.1`, `Bun 1.2.21`, `Node.js v24.10.0`, `Deno 2.9.6`). All four packs share one upstream submission prerequisite: **cutting pinned multi-platform GitHub Releases** for `taut-lang/{carve,gantry,pivot,wasmvm}` (auto-monitored via `drift-check` `PIN_RELEASE_AVAILABLE`).

| Sub-Compiler Pack | Upstream Targets | Measured Commit & Parity | Release & Engineering Gates Before Upstream PR |
|---|---|---|---|
| **`entries/carve-benchmarks/`** (`carve` C++23 + `--verify-c`) | `zupat/related_post_gen`, `kostya/benchmarks`, `sosy-lab/benchmarking/fm-tools` (SV-COMP 2027) | `carve@8553779` (`11,159` proofs): **4/4 bit-exact vs Clang 22.1.8** (`bf` **1.12s beats Clang 1.14s**; `matmul` 2.32s; `base64` 866ms; `related_post_gen` 5k/20k/60k `verify.py` PASS); `--verify-c` C17 4 PROVED / 1 UB REFUTED & C++26 1 PROVED / 1 REFUTED | 1) Tag multi-platform `taut-lang/carve` release + Zenodo archive for SV-COMP; 2) Fix 3 honestly logged LLVM 23 `libc++` lowering gaps (`std::array` copy-assign MIR check, `std::string::__move_assign` KBC callee, `std::vector<Post>` non-trivial realloc) + add `-stdlib=libc++` PCH/DCE. |
| **`entries/gantry-benchmarks/`** (`gantry` Go 1.24–1.28) | `zupat/related_post_gen`, `kostya/benchmarks`, `http-arena/HttpArena`, `golang/benchmarks` (Sweet) | `gantry@18154df` (`28,844` proofs): **5/5 byte-exact vs Go 1.27.4** (`related_post_gen` 5k/20k/60k `byte_eq=True` + `verify.py` PASS, compute **22.68ms = 1.10x Go**; `base64` 1.21s; `bf` 1.12s; `http_arena` live TCP PASS; **3.0x–7.0x smaller binaries** on 4/5 & **1.2x–2.0x lower RSS** on 4/5) | 1) Tag multi-platform `taut-lang/gantry` release; 2) Address 3 honestly logged perf gaps before `HttpArena` / `related_post_gen` PRs: buffered `encoding/json.NewEncoder` (wall-time gap at 60k), subslice BCE in `matmul(1500)`, and `net/http` whole-program binary/compile-RSS pruning. |
| **`entries/pivot-benchmarks/`** (`pivot` Python 3.14t) | `python/pyperformance`, `zupat/related_post_gen` | `pivot@bb77077` (`11,427` proofs): **8/8 exact parity vs CPython 3.14.8 & 3.14.7t** (`verify.py` PASS on 5k); 0-annotation Kova Tier-2 JIT **`437.0x`** on `matmul_256` (`1.49ms`) & **`84.4x`** on `nbody_loop` (`1.94ms`); **2.3x–3.0x lower RSS** on 4/5 `pyperformance` | 1) Tag multi-platform `taut-lang/pivot` release; 2) Expand Tier-2 JIT eligibility to unmodified `pyperformance` idioms (`UNPACK_SEQUENCE`, `enumerate`/`zip`, slice-step assignment, `__slots__` method inlining, polymorphic `Task` dispatch, `defaultdict`) to eliminate VM fallback (`0.01x–0.09x`) before public `pyperformance` / `related_post_gen` submission. |
| **`entries/wasmi-benchmarks/`** (`wasmvm` Wasm 3.0) | `wasmi-labs/wasmi-benchmarks` | `wasmvm@60bf430` (`18,717` proofs): **9/9 exact parity across 6 runtimes** (7 official `wasmi-benchmarks` WAT + 2 compute WAT); **9/9 cold CLI sweep vs Wasmtime 48.0.1** (**1.08x–1.78x faster**, **3.7x–4.2x less RSS**, **21x smaller bin**); **#1 warm** on `fibonacci-tail` (**0.552ms**, **14.7x < Bun**), `counter-local` (`0.257ms`), `bulk-ops` (`0.495ms`), `sieve-primes` (`0.518ms`), `fibonacci-iter` (`0.552ms`) | 1) Tag multi-platform `taut-lang/wasmvm` release publishing both CLI binary and `@ffi.export` static library (`libwasmvm.a`) for Rust Criterion integration in `wasmi-labs/wasmi-benchmarks`; 2) Tune Tier-2 FP64 inner-loop scheduling on `matmul-f64`. |

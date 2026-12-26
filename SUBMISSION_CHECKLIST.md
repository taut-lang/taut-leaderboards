# Upstream Submission Readiness Checklist (Waves 1–3)

> Audited read-only against live upstream `HEAD` commits on **2026-12-26**. Zero external PRs are opened automatically by CI; each pack below is verified ready for one-shot upstream PR submission once authorized.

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

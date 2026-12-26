# `Beneficial-AI-Foundation/vericoding` — Pure-Taut Formal Verification Track

Upstream-PR-ready **Taut** language track package for [`Beneficial-AI-Foundation/vericoding`](https://github.com/Beneficial-AI-Foundation/vericoding), aligned 1:1 with the existing **Dafny**, **Verus**, and **Lean 4** tracks under strict **`D-84` Zero-Benchmark-Hack** and **100% Pure-Taut (`0` Python)** governance.

## Upstream Contract Analysis (`Beneficial-AI-Foundation/vericoding`)

Inspecting upstream `Beneficial-AI-Foundation/vericoding` shows four exact integration points required to add a new verification language track alongside Dafny (`2,334` tasks), Verus (`2,166` tasks), and Lean 4 (`6,368` tasks):

1. **Language Configuration (`config/language_config.toml`)**: declares `[taut]` extension (`.taut`), `TAUT_PATH` env var, fail-closed `verify_command`, keywords, immutable `spec_patterns`, and `forbidden_cheat_patterns`. Provided ready to append in [`config/language_config.taut.toml`](config/language_config.taut.toml).
2. **Synthesis & Repair Prompts (`src/taut/prompts.yaml`)**: defines `generate_code` and `fix_verification` JSON-array replacement prompts over `<vc-helpers>` and `<vc-code>` placeholders. Provided in [`config/prompts.yaml`](config/prompts.yaml).
3. **Structured Tag-Separated Task Files (`<vc-preamble>`, `<vc-helpers>`, `<vc-spec>`, `<vc-code>`)**:
   - Immutable specification templates: [`problems/specs/`](problems/specs/) (`24` `.taut.spec` files with empty `<vc-helpers>` and unimplemented `<vc-code>`).
   - Verified golden Pure-Taut solutions: [`problems/solutions/`](problems/solutions/) (`24` isolated `.taut` solution packages whose `<vc-preamble>` and `<vc-spec>` match their `.taut.spec` byte-for-byte).
   - Machine-readable catalog: [`problems/manifest.json`](problems/manifest.json) mapping all 24 tasks across upstream source families (`dafnybench`, `verified_cogen`, `humaneval`, `verina`, `numpy_simple`, `numpy_triple`, `apps`, `bignum`) plus systems invariants (`RingBuffer`, `BoundedStack`).
4. **Anti-Cheat & Spec-Preservation Gate (`cheat_checker.py` equivalent in Pure Taut)**:
   - Unlike Dafny (`assume {:axiom} false`), Verus (`assume(false)`), and Lean 4 (`sorry`/`axiom`), Taut **has no built-in `assume(...)` primitive in ordinary code** (`E0201` compile error) and **rejects `sorry()` fail-closed** (`E0751`).
   - Our Pure-Taut evaluator ([`harness/eval.taut`](harness/eval.taut), [`harness/main.taut`](harness/main.taut)) enforces a 3-layer fail-closed gate:
     1. **Byte-for-byte `<vc-preamble>` + `<vc-spec>` lock** (blocks weakened `ensures true` or altered contracts).
     2. **Static bypass scanner** over editable `<vc-helpers>` / `<vc-code>` sections (`assume(`, `@verify.assume`, `@verify.trust`, `@verify.axiom`, `@verify.opaque`, `sorry(`, `unsafe{`, `@allow(`).
     3. **Live Taut Verifier + Phase 3B.1 Spec-Sufficiency Auditor**:
        ```bash
        taut check --audit-specs --max-unknown 0 --fail-on-unproved-unsafe --json <solution.taut>
        ```
        Rejects any counterexample, undetermined (`unknown`) obligation, unproved `unsafe{}`, unsatisfiable precondition (`unsat_preconditions > 0`), unrealizable postcondition, redundant clause, or unreachable branch.

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified for `x86_64-unknown-linux-gnu` and `aarch64-unknown-linux-gnu`, shipping both `bin/taut` full L0+L1-Z3+Spec-Audit driver and `bin/tautc` Stage-3 Pure-Taut `--require-full-coverage` compiler)
- **Kova**: `v1.4.0` (SHA-256 verified)
- **SMT Backend**: Z3 (bundled in [`Dockerfile`](Dockerfile) for L1-Z3 verification)

## Verification & Anti-Cheat Highlights

See [`BENCHMARK.md`](BENCHMARK.md) for the complete per-task proof breakdown and adversarial negative-control table generated directly by the Pure-Taut evaluator.

- **Golden Suite (`24 / 24` PASS, `0 unsafe{}`)**: **388 machine-checked proofs** (`268` L0-fast + `120` L1-Z3; `39` bounds checks statically elided, `60` overflow-free arithmetic ops, `0` spec-sufficiency issues).
- **Sub-Second Turnaround**: **43 ms median** wall-clock verification time per problem (**1.42 s total** cold across all 24 isolated tasks, including process spawn, L0-fast, Z3 SMT, and `--audit-specs`).
- **Adversarial Anti-Cheat Gate (`7 / 7` REJECTED, `0` False Accepts)**: `assume(false)` bypass, `sorry()` tactic hole, weakened `ensures true`, broken postcondition implementation, `unsafe{}` escape hatch, unsatisfiable vacuous `requires`, and raw `.taut.spec` unimplemented placeholder are all **100% rejected fail-closed**.
- **Stage-3 Pure-Taut `tautc check --require-full-coverage` Cross-Check**: `0` false refutations across all 24 tasks; pure piecewise/linear tasks (`VT13`) certify directly under Stage-3 L0-only `--require-full-coverage`, while quantified `forall`/loop-invariant/ADT-induction tasks verify via full L0+L1-Z3 `taut check` (configurable via `--tautc-bin`).
- **Evaluator Self-Verification**: `entries/vericoding/harness/` is itself formally verified (**2,791 proofs**) with `4 / 4` unit + live integration tests passing (`live=0`, zero Perceus leaks).

## Local Reproduction & Docker

```bash
# 1. Verify formatting, style, and evaluator tests
taut fmt --check entries/vericoding/harness entries/vericoding/problems/solutions
lint_style --strict --deny-warnings --max-file-loc 1450 entries/vericoding
taut test --backend kova entries/vericoding/harness/harness_test.taut

# 2. Build and run the Pure-Taut Vericoding evaluator & anti-cheat gate
taut build --backend kova --opt O2 entries/vericoding/harness/main.taut -o /tmp/vericoding-eval
/tmp/vericoding-eval --root entries/vericoding --anti-cheat --md-out entries/vericoding/BENCHMARK.md

# 3. Reproducible Docker container (SHA-256-pinned taut v0.8.0 + kova v1.4.0)
docker build -t taut-vericoding entries/vericoding
docker run --rm taut-vericoding
```

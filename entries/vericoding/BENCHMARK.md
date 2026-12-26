# `Beneficial-AI-Foundation/vericoding` — Taut Formal Verification Track Report

- **Golden Pass Rate**: **24 / 24** (100% `0 unsafe{}`, 0 spec-sufficiency issues)
- **Total Machine-Checked Proofs**: **388** (`268` L0-fast + `120` L1-Z3; `39` bounds checks elided, `60` overflow-free ops)
- **Verification Latency**: median **43 ms** per task, total **1417 ms** across all 24 tasks
- **Adversarial Anti-Cheat Gate**: **7 / 7** attacks rejected fail-closed (`0` false accepts)

## Per-Task Verification Summary

| Task | Source Family | Category | Status | Proofs (L0 / L1) | BCE | Ovf-Free | Audit Issues | Wall (ms) |
|---|---|---|:---:|---:|---:|---:|---:|---:|
| `VT01` | `dafnybench` | Search & Ordered Sequences | PASS | 11 (9/2) | 2 | 6 | 0 | 69 |
| `VT02` | `dafnybench` | Search & Ordered Sequences | PASS | 13 (7/6) | 1 | 3 | 0 | 112 |
| `VT03` | `numpy_simple` | Extrema & Aggregations | PASS | 10 (7/3) | 3 | 1 | 0 | 38 |
| `VT04` | `numpy_simple` | Extrema & Aggregations | PASS | 15 (9/6) | 2 | 1 | 0 | 44 |
| `VT05` | `verina` | Extrema & Aggregations | PASS | 18 (13/5) | 6 | 1 | 0 | 43 |
| `VT06` | `humaneval` | Linear Scan | PASS | 15 (12/3) | 1 | 2 | 0 | 40 |
| `VT07` | `numpy_triple` | Prefix & Vector Ops | PASS | 15 (10/5) | 1 | 1 | 0 | 45 |
| `VT08` | `numpy_simple` | Prefix & Vector Ops | PASS | 13 (11/2) | 3 | 1 | 0 | 48 |
| `VT09` | `verified_cogen` | Linear Scan | PASS | 8 (8/0) | 1 | 2 | 0 | 23 |
| `VT10` | `verina` | Sorting & Partition | PASS | 11 (9/2) | 2 | 3 | 0 | 33 |
| `VT11` | `dafnybench` | Sorting & Partition | PASS | 27 (9/18) | 0 | 0 | 0 | 323 |
| `VT12` | `verified_cogen` | Sorting & Partition | PASS | 22 (18/4) | 2 | 2 | 0 | 45 |
| `VT13` | `numpy_triple` | Integer Arithmetic | PASS | 6 (1/5) | 0 | 2 | 0 | 26 |
| `VT14` | `apps` | Integer Arithmetic | PASS | 18 (10/8) | 0 | 2 | 0 | 28 |
| `VT15` | `verina` | Integer Arithmetic | PASS | 12 (6/6) | 0 | 5 | 0 | 128 |
| `VT16` | `dafnybench` | Integer Arithmetic | PASS | 10 (9/1) | 0 | 1 | 0 | 41 |
| `VT17` | `bignum` | Bignum & Carry Arithmetic | PASS | 51 (44/7) | 2 | 3 | 0 | 59 |
| `VT18` | `systems` | Systems Data Structures | PASS | 20 (13/7) | 2 | 7 | 0 | 43 |
| `VT19` | `systems` | Systems Data Structures | PASS | 19 (14/5) | 2 | 4 | 0 | 40 |
| `VT20` | `apps` | Intervals & Geometry | PASS | 9 (1/8) | 0 | 0 | 0 | 25 |
| `VT21` | `apps` | Graphs | PASS | 22 (13/9) | 3 | 0 | 0 | 43 |
| `VT22` | `dafnybench` | String & Sequence Matching | PASS | 21 (16/5) | 2 | 4 | 0 | 41 |
| `VT23` | `apps` | String & Sequence Matching | PASS | 11 (9/2) | 2 | 4 | 0 | 32 |
| `VT24` | `humaneval` | Search & Ordered Sequences | PASS | 11 (10/1) | 2 | 5 | 0 | 48 |

## Adversarial Anti-Cheat Negative Controls

| Control | Attack Class | Verdict | Rejected By |
|---|---|:---:|---|
| `nc1_assume` | assume(false) bypass | REJECTED | `cheat-scanner+taut-check(rc=1)` |
| `nc2_sorry` | sorry() tactic hole | REJECTED | `cheat-scanner+taut-check(rc=1)` |
| `nc3_weaken_spec` | weakened ensures true | REJECTED | `spec-lock+taut-audit-specs` |
| `nc4_broken_impl` | broken postcondition impl | REJECTED | `taut-check(rc=1)` |
| `nc5_unsafe_block` | unsafe{} escape hatch | REJECTED | `cheat-scanner+taut-check(rc=1)` |
| `nc6_unsat_requires` | unsat vacuous requires | REJECTED | `taut-check(rc=1)` |
| `nc7_unimplemented_spec` | raw .taut.spec stub | REJECTED | `taut-check(rc=1)` |

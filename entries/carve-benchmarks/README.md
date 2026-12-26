# `carve` (C++23 & C17 Verifier) — Wave-4 Sub-Compiler Leaderboard Pack

Upstream-aligned, reproducible **C++23 & SV-COMP 2027** benchmark pack for [`taut-lang/carve`](https://github.com/taut-lang/carve) (`carve` / `carve++`) — a formally verified standalone ISO C89–C23 and ISO C++98–C++26 compiler written in **100% Pure Taut + Kova** (zero LLVM dependencies, `11,159` Taut proofs verified).

## Included Upstream-Aligned Workloads (`D-84` Zero-Benchmark-Hack)

1. **`related_post_gen/main.cpp`** ([`zupat/related_post_gen`](https://github.com/zupat/related_post_gen)):
   - Clean, standalone ISO C++23 implementation with **zero tag-count specialization** (arbitrary UTF-8 tags and `100+` tag vocabularies via dynamic open-addressing hash interner + CSR inverted index), zero third-party headers, and runtime RFC 8259 JSON parsing/serialization.
   - Compiles identically with `carve++ -stdlib=libc++ -std=c++23 -O3` and `clang++ -stdlib=libc++ -std=c++23 -O3`.
   - Verified `100%` bit-exact JSON equality against `clang++ -O3` across `5k` (`verify.py` PASS), `20k`, and `60k` posts.
2. **`kostya/{base64,matmul,brainfuck}.cpp`** ([`kostya/benchmarks`](https://github.com/kostya/benchmarks)):
   - `base64.cpp`: verifies `"hello" <-> "aGVsbG8="` and `"world" <-> "d29ybGQ="`, then encodes/decodes `131,072 B x 8,192` tries (exact sums `1431666688` / `1073741824`).
   - `matmul.cpp`: self-checks `|calc(101) - (-18.67)| <= 0.1`, then computes strict IEEE-754 transposed `1500 x 1500` FP64 multiplication (exact `-287.000333`).
   - `brainfuck.cpp`: dynamic doubling tape starting at size `1`, one-by-one op dispatch (zero instruction squashing or zero-loop shortcuts), Fletcher-16-mod-255 checksum self-check on `"Hello World!\n"`, honors `QUIET` (`bench.b` exact `Output checksum: 23280`).
3. **`svcomp_readiness/`** ([`sv-comp.sosy-lab.org`](https://sv-comp.sosy-lab.org/) / `sosy-lab/benchmarking/fm-tools`):
   - `reach_and_overflow.c`: pre-optimization Z3 `QF_BV` verification (`carve --verify-c -std=c17`) catching signed overflow UB (`pick_overflow_bug`: witness `a=2147483647, b=0`) BEFORE any optimizer can fold `a + 1 > a`, while proving `4/4` safe integer kernels UB-free across all `2^64` inputs, plus `-fwrapv --contract` counterexample refutation.
   - `cxx26_contracts.cpp`: C++26 P2900R14 `pre`/`post` bounded-loop verification (`carve --verify-c -std=c++26 -fcontracts`, `1 PROVED` + `1 REFUTED` with witness `n=8 -> result=28`).
   - `carve-fm-tools.yaml`: draft SV-COMP 2027 `fm-tools` v2.0 descriptor.

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)
- **Carve**: `main@8553779` (`11,159` compiler proofs verified; `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max vs Homebrew Clang 22.1.8 `-O3`)

See [`RESULTS.md`](RESULTS.md) for the complete apples-to-apples tables (compile speed, runtime min/median, peak RSS, binary size, exact checksums, `--verify-c` transcripts, and honest LLVM 23 `libc++` gaps discovered during testing).

- **`kostya/brainfuck (bench.b)`**: **`carve++ -O3` = `1,119.6 ms`** median (`min 1,115.0 ms`) — **beats `clang++ 22.1.8 -O3` (`1,141.3 ms`) by `1.02x`**, exact `Output checksum: 23280`.
- **`kostya/matmul (1500)`**: **`carve++ -O3` = `2,321.9 ms`** vs `clang++ -O3` `1,908.9 ms` (`1.22x`), exact `-287.000333`.
- **`kostya/base64`**: **`carve++ -O3` = `865.9 ms`** (`0.34 s` enc / `0.52 s` dec) vs `clang++ -O3` `678.3 ms` (`1.28x`), exact `1431666688 / 1073741824`.
- **`zupat/related_post_gen` (`5k` / `20k` / `60k`)**: `verify.py` **PASS** & **100% bit-exact JSON** vs `clang++ -O3` (`22.76 ms` / `345.59 ms` / `3,127.87 ms` compute vs Clang `13.50 ms` / `208.68 ms` / `1,866.05 ms`, lower RSS at `20k`: `21.81 MiB` vs `21.95 MiB`).
- **`SV-COMP 2027` (`carve --verify-c`)**: `4 PROVED / 1 REFUTED` on `reach_and_overflow.c` (`37.6 ms`), `1 REFUTED` on `-fwrapv --contract` (`26.8 ms`), `1 PROVED / 1 REFUTED` on C++26 P2900 contracts (`136.3 ms`).

## Local Reproduction

```bash
# Compile & run all 4 C++23 workloads against unmodified LLVM libc++
carve++ -stdlib=libc++ -isystem <llvm-include-c++-v1> -std=c++23 -O3 related_post_gen/main.cpp -o /tmp/rpg_carve
carve++ -stdlib=libc++ -isystem <llvm-include-c++-v1> -std=c++23 -O3 kostya/base64.cpp -o /tmp/b64_carve
carve++ -stdlib=libc++ -isystem <llvm-include-c++-v1> -std=c++23 -O3 kostya/matmul.cpp -o /tmp/mm_carve
carve++ -stdlib=libc++ -isystem <llvm-include-c++-v1> -std=c++23 -O3 kostya/brainfuck.cpp -o /tmp/bf_carve

# Run SV-COMP 2027 pre-optimization C/C++26 formal verifier
carve --verify-c -std=c17 svcomp_readiness/reach_and_overflow.c
carve --verify-c -std=c++26 -fcontracts svcomp_readiness/cxx26_contracts.cpp
```

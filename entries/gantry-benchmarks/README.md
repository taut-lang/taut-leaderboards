# `gantry` (Go 1.24–1.28) — Wave-4 Sub-Compiler Leaderboard Pack

Upstream-aligned, reproducible **Go** benchmark and leaderboard readiness pack for [`taut-lang/gantry`](https://github.com/taut-lang/gantry) — a formally verified standalone Go 1.24–1.28 native compiler written in **100% Pure Taut + Kova** (zero local `go` binary dependency, zero LLVM dependency, 100% Pure-Taut Go runtime, `28,844` compiler proofs + `2,175` runtime proofs verified).

## Included Upstream-Aligned Workloads (`D-84` Zero-Benchmark-Hack)

1. **`related_post_gen/main.go`** ([`zupat/related_post_gen`](https://github.com/zupat/related_post_gen)):
   - Direct upstream-aligned standard Go entry (`encoding/json`, `fmt`, `os`, `runtime`, `time`), zero tag-count specialization, honoring `RELATED_POSTS_IN`/`RELATED_POSTS_OUT` with upstream default paths.
   - Compiles cleanly with `gantry build --opt O3` and `go build`, producing **byte-for-byte identical JSON (`byte_eq=True`)** to official Go 1.27.4 across `5k` (`verify.py` PASS), `20k`, and `60k` posts.
2. **`kostya/{base64,matmul,brainfuck}/main.go`** ([`kostya/benchmarks`](https://github.com/kostya/benchmarks)):
   - `base64/main.go`: uses untouched GOROOT `encoding/base64` (`StdEncoding`), verifies `"hello"`/`"world"`, encodes & decodes `131,072 B x 8,192` tries (exact sums `1431666688` / `1073741824`).
   - `matmul/main.go`: self-checks `|calc(101) - (-18.67)| <= 0.1`, strict IEEE-754 transposed `1500 x 1500` FP64 multiply (exact `-287.000333`).
   - `brainfuck/main.go`: dynamic doubling tape starting at size `1`, one-by-one op execution (zero instruction squashing), Fletcher-16-mod-255 self-check on `"Hello World!\n"`, honors `QUIET` (`bench.b` exact `Output checksum: 23280`).
3. **`http_arena/{main.go,meta.json}`** ([`http-arena/HttpArena`](https://http-arena.com/)):
   - Standard Go `net/http` + `encoding/json` server implementing `/plaintext` and `/json` plus `--self-test`. Compiled natively with `gantry --opt O3` and live-verified over TCP HTTP/1.1 loopback (`5.75 MiB` RSS vs Go `10.38 MiB`).
4. **`sweet_readiness.json`** ([`golang/benchmarks` Sweet](https://pkg.go.dev/golang.org/x/benchmarks/sweet)):
   - Structured Go Sweet suite readiness matrix and conformance baseline (`70/70` std_compat, `143/179` external `llgo2/test/std`, `2,485/2,509` `$GOROOT/test`).

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)
- **Gantry**: `main@18154df` (`28,844` compiler proofs + `2,175` runtime proofs verified; `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max vs Official Go 1.27.4)

See [`RESULTS.md`](RESULTS.md) for the full head-to-head tables and honest compiler/runtime bottleneck analysis.

- **5/5 Byte-Exact Parity vs Go 1.27.4**: `related_post_gen` (`5k`/`20k`/`60k` `byte_eq=True` + `verify.py` PASS), `base64` (`1431666688`/`1073741824`), `matmul(1500)` (`-287.000333`), `brainfuck(bench.b)` (`23280`), and `http_arena` (live `/plaintext` & `/json` PASS).
- **3.0x–7.0x Smaller Native Binaries on 4/5 Workloads**: `matmul` **`348.5 KiB`** (6.86x < Go `2.33 MiB`), `brainfuck` **`348.5 KiB`** (6.96x < Go `2.37 MiB`), `base64` **`612.8 KiB`** (3.96x < Go `2.37 MiB`), `related_post_gen` **`1.23 MiB`** (2.99x < Go `3.66 MiB`).
- **Lower Peak Runtime RSS on 4/5 Workloads**: `brainfuck` **`2.33 MiB`** vs `4.61 MiB` (1.98x less), `http_arena` **`5.75 MiB`** vs `10.38 MiB` (1.81x less), `related_5k` **`16.31 MiB`** vs `23.16 MiB` (1.42x less), `related_20k` **`50.73 MiB`** vs `61.45 MiB` (1.21x less).
- **Core Compute Parity**: `related_5k` compute **`22.68 ms`** vs Go `20.55 ms` (`1.10x`), `base64` **`1,207.4 ms`** vs `961.1 ms` (`1.26x`), `brainfuck` **`1,124.0 ms`** vs `861.6 ms` (`1.30x`).
- **Honest Gaps Identified**: `encoding/json.NewEncoder` reflection/unbuffered-write overhead on 60k JSON output (`59.2 s` wall vs `2.60 s` compute), dense FP64 subslice BCE in `matmul(1500)` (`14.82 s` vs Go `3.49 s`), and `net/http` binary/compile-RSS pruning (`12.88 MiB`).

## Local Reproduction

```bash
export GANTRY_RT_KBC=/path/to/gantry_rt.kbc
gantry build related_post_gen/main.go --opt O3 -o /tmp/related_gantry
gantry build kostya/base64/main.go --opt O3 -o /tmp/base64_gantry
gantry build kostya/matmul/main.go --opt O3 -o /tmp/matmul_gantry
gantry build kostya/brainfuck/main.go --opt O3 -o /tmp/bf_gantry
gantry build http_arena/main.go --opt O3 -o /tmp/http_arena_gantry
/tmp/http_arena_gantry --self-test
```

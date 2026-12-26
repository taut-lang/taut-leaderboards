# `gantry` (Go 1.24–1.28) — Sub-Compiler Leaderboard Pack

Upstream-aligned, reproducible **Go** benchmark and leaderboard readiness pack for [`taut-lang/gantry`](https://github.com/taut-lang/gantry) — a formally verified standalone Go 1.24–1.28 native compiler written in **100% Pure Taut + Kova** (zero local `go` binary dependency, zero LLVM dependency, 100% Pure-Taut Go runtime, `30,125` unit-test proofs + `4,821` runtime proofs verified).

## Included Upstream-Aligned Workloads (`D-84` Zero-Benchmark-Hack)

1. **`related_post_gen/main.go`** ([`zupat/related_post_gen`](https://github.com/zupat/related_post_gen)):
   - Direct upstream-aligned standard Go entry (`encoding/json`, `fmt`, `os`, `runtime`, `time`), zero tag-count specialization, honoring `RELATED_POSTS_IN`/`RELATED_POSTS_OUT` with upstream default paths.
   - Compiles cleanly with `gantry build --opt O3` and `go build`, producing **byte-for-byte identical JSON (`diff rc=0`)** to official Go 1.27.4 across `5k` (`verify.py` PASS), `20k`, and `60k` posts.
2. **`kostya/{base64,matmul,brainfuck}/main.go`** ([`kostya/benchmarks`](https://github.com/kostya/benchmarks)):
   - `base64/main.go`: uses untouched GOROOT `encoding/base64` (`StdEncoding`), verifies `"hello"`/`"world"`, encodes & decodes `131,072 B x 8,192` tries (exact sums `1431666688` / `1073741824`).
   - `matmul/main.go`: self-checks `|calc(101) - (-18.67)| <= 0.1`, strict IEEE-754 transposed `1500 x 1500` FP64 multiply (exact `-287.000333`).
   - `brainfuck/main.go`: dynamic doubling tape starting at size `1`, one-by-one op execution (zero instruction squashing), Fletcher-16-mod-255 self-check on `"Hello World!\n"`, honors `QUIET` (`bench.b` exact `Output checksum: 23280`).
3. **`http_arena/{main.go,meta.json}`** ([`http-arena/HttpArena`](https://http-arena.com/)):
   - Standard Go `net/http` + `encoding/json` server implementing `/plaintext` and `/json` plus `--self-test`. Compiled natively with `gantry --opt O3` (`7.37 MiB` binary = `1.20×` smaller than Go's `8.85 MiB`, `5.83 MiB` live RSS vs Go `10.38 MiB`) and live-verified over TCP HTTP/1.1 loopback.
4. **`sweet_readiness.json`** ([`golang/benchmarks` Sweet](https://pkg.go.dev/golang.org/x/benchmarks/sweet)):
   - Structured Go Sweet suite readiness matrix and conformance baseline (`70/70` `std_compat`, `143/179` external `llgo2/test/std`, `2,485/2,509` `$GOROOT/test`).

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)
- **Gantry**: pinned `main@18154df`; Wave-5 staged branch `perf/leaderboard-beat-go-matmul-json-http@40c37e5` (`30,125` proofs, `70/70` `std_compat`, `pending-release` for multi-platform GitHub Release tarball)

## Headline Measured Results (Apple M4 Max: Wave-5 `gantry@40c37e5` vs Official Go 1.27.4)

See [`RESULTS.md`](RESULTS.md) for the full before-vs-after tables, hardware cycle/instruction counters, and remaining cold-compile notes.

- **Beats `go1.27.4` Across the Board with 5/5 Byte-Exact Parity**:
  - **`kostya/matmul(1500)`**: **`2,216.8 ms`** (`7.29B` cyc) vs Go `3,298.0 ms` (`11.04B` cyc) — **`1.49×` faster wall**, **`8.21×` smaller bin** (`0.28 MiB` vs `2.33 MiB`).
  - **`kostya/base64`**: **`1,043.8 ms`** (`3.39B` cyc) vs Go `1,544.6 ms` (`5.04B` cyc) — **`1.48×` faster wall**, **`4.40×` smaller bin** (`0.54 MiB` vs `2.37 MiB`).
  - **`related_post_gen` (`5k` / `20k` / `60k`)**: 60k wall slashed **`59.2 s -> 1.85 s` (`32.0×` speedup)**, beating Go on compute (`1,666.5 ms` vs `1,689.2 ms`), hardware cycles, and instructions (`5.67×` smaller bin: `0.65 MiB` vs `3.66 MiB`; `1.48×` lower RSS at 5k).
  - **`kostya/brainfuck (bench.b)`**: **`2.801B` cycles** (`804.4 ms` wall) vs Go `2.872B` cycles (`779.5 ms`) — **beats Go on hardware cycles (`-2.5%`), `-10.7%` insts, `1.90×` lower RSS (`2.31 MiB`), and `8.33×` smaller bin (`0.28 MiB`)**.
  - **`http_arena` (`net/http`)**: **`7.37 MiB`** binary — **`1.20×` smaller than Go `8.85 MiB`** (`-42.9%` vs Wave-4 `12.89 MiB`) and **`5.83 MiB` live RSS** (`1.78×` lower than Go `10.38 MiB`), live TCP `/plaintext` & `/json` PASS.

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

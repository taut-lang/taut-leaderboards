# `kostya/benchmarks` — Pure-Taut Entry Pack

Upstream-PR-ready, formally verified Pure-Taut entries for [`kostya/benchmarks`](https://github.com/kostya/benchmarks) (`base64`, `matmul`, `brainfuck`, `json`) conforming strictly to upstream self-verification fixtures, `xtime.rb` TCP `127.0.0.1:9001` notifications, and **`D-84` Zero-Benchmark-Hack** rules (`0 unsafe{}`, zero FFI, zero instruction squashing).

## Rules Compliance Checklist (`kostya/benchmarks` + `D-84`)

- **[`base64/main.taut`](base64/main.taut)** (`3,068` proofs, `0 unsafe{}`): verifies `"hello" <-> "aGVsbG8="` and `"world" <-> "d29ybGQ="`, then encodes & decodes `131,072` bytes × `8,192` iterations using `std.encoding.base64` (exact upstream sums `1431666688` / `1073741824`).
- **[`matmul/main.taut`](matmul/main.taut)** (`2,878` proofs, `0 unsafe{}`): self-checks `|calc(101) - (-18.67)| <= 0.1` (`-18.671667`), then runs transposed dense `Float` matrix multiplication (`n=1500` exact `-287.000333`).
- **[`brainfuck/main.taut`](brainfuck/main.taut)** (`2,973` proofs, `0 unsafe{}`): tape starts at size `1` and dynamically doubles on rightward move; executes every instruction one-by-one via `@derive(Eq) enum BfOp` (zero instruction squashing or `[-]` shortcuts); self-checks Fletcher-16-mod-255 checksum on `"Hello World!\n"` and honors `QUIET` env var (`bench.b` exact `Output checksum: 23280`).
- **[`json/main.taut`](json/main.taut)** (`3,245` proofs, `0 unsafe{}`): self-checks key-order-independent `Coordinate { x, y, z }` parsing, then parses `524,288` coordinate objects (`~80 MB` JSON from `generate_json.rb`) using zero-AST streaming `@derive(Deserialize)` (`std.encoding.json.from_json_string`), ignoring unknown `name`/`opts`/`info` fields.
- **Upstream `xtime.rb` Compatibility**: All 4 entries send start/stop notifications to `127.0.0.1:9001` via `std.os.net.TcpStream.connect_timeout` when `xtime.rb` is listening and silently proceed when invoked standalone. See [`Makefile.snippet`](Makefile.snippet) for upstream `common/commands.mk` and per-benchmark `Makefile` targets.

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)

## Live Measured Highlights (Apple M4 Max)

See [`BENCHMARK.md`](BENCHMARK.md) for full apples-to-apples tables against C (`clang -O3`) and Ruby reference fixtures on the exact same machine.

- **`matmul(1500)`**: exact **`-287.000333`** — **Taut (`llvm -O3`) = `2.90 s`** / **Taut (`kova -O3`) = `3.03 s`** (**within 6.2%–11.0% of C `clang -O3` `2.73 s`**), `75.8–78.2 KB` binary, `2,878` formal proofs (`0 unsafe{}`).
- **`brainfuck(bench.b)`**: exact **`Output checksum: 23280`** — **Taut (`kova -O3`) = `1.77 s`** min (**1.46x faster than Taut LLVM `-O3` `2.59 s`**, within **1.39x of C `clang -O3` `1.28 s`**), `97.2 KB` binary, `2,973` proofs (`0 unsafe{}`).
- **`json` (`524,288` coords, `~80 MB`)**: exact 13+-digit coordinate average parity (Kova == LLVM bit-for-bit) — **Taut (`llvm -O3`) = `665.1 ms`** / **Taut (`kova -O3`) = `750.5 ms`** (`~110–120 MB/s` streaming JSON deserialization, `117.4–128.4 KB` binary, `3,245` proofs).
- **`base64` (`131,072 B × 8,192`)**: exact **`1431666688`** encode / **`1073741824`** decode — `6.17 s` LLVM `-O3` / `11.58 s` Kova `-O3` via `std.encoding.base64` (`93.1–95.7 KB` binary, `3,068` proofs).

## Local Verification & Build

```bash
taut fmt --check entries/kostya-benchmarks
lint_style --strict --deny-warnings --max-file-loc 1450 entries/kostya-benchmarks
taut test --backend kova entries/kostya-benchmarks/base64/base64_test.taut
taut test --backend kova entries/kostya-benchmarks/matmul/matmul_test.taut
taut test --backend kova entries/kostya-benchmarks/brainfuck/brainfuck_test.taut
taut test --backend kova entries/kostya-benchmarks/json/json_test.taut
docker build -t taut-kostya-benchmarks entries/kostya-benchmarks
```

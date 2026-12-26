# `hanabi1224/Programming-Language-Benchmarks` — Pure-Taut Entry Pack

Upstream-PR-ready, formally verified Pure-Taut entries for [`hanabi1224/Programming-Language-Benchmarks`](https://github.com/hanabi1224/Programming-Language-Benchmarks) (`spectral-norm`, `nbody`, `binarytrees`, `mandelbrot`), supporting both **Taut Kova `-O3`** and **Taut LLVM `-O3`** toolchains under strict **`D-84` Zero-Benchmark-Hack** rules (`0 unsafe{}`, zero FFI, strict IEEE-754 arithmetic).

## Included Upstream Integration Artifacts

- [`bench_taut.yaml`](bench_taut.yaml): exact upstream `bench/bench_taut.yaml` problem & compiler environment specification (`taut/kova` + `taut/llvm`).
- [`Dockerfile`](Dockerfile): SHA-256-pinned `taut v0.8.0` + `kova v1.4.0` Linux container (`x86_64` and `arm64`).
- [`spectral-norm/main.taut`](spectral-norm/main.taut) -> upstream `bench/algorithm/spectral-norm/1.taut` (`2,609` proofs, `0 unsafe{}`)
- [`nbody/main.taut`](nbody/main.taut) -> upstream `bench/algorithm/nbody/1.taut` (`2,551` proofs, `0 unsafe{}`)
- [`binarytrees/main.taut`](binarytrees/main.taut) -> upstream `bench/algorithm/binarytrees/1.taut` (`2,552` proofs, genuine recursive `enum Tree`, Perceus RC `live=0`, `0 unsafe{}`)
- [`mandelbrot/main.taut`](mandelbrot/main.taut) -> upstream `bench/algorithm/mandelbrot/1.taut` (`2,636` proofs, Pure-Taut RFC 1321 MD5 + strict IEEE-754 Mandelbrot, `0 unsafe{}`)

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)

## Upstream Exact Output Verification (`10 / 10` Byte-for-Byte PASS)

Every upstream `_out` test fixture in `hanabi1224/Programming-Language-Benchmarks` matches **byte-for-byte** on BOTH `--backend kova --opt O3` and `--backend llvm --opt O3`:

| Problem | Verified Upstream Fixtures | Status (Kova & LLVM `-O3`) |
|---|---|---|
| `spectral-norm` | `2_out` (`1.183350177`), `100_out` (`1.274219991`), `101_out` (`1.274220109`) | **3 / 3 EXACT MATCH** |
| `nbody` | `1000_out` (`-0.169075164` / `-0.169087605`), `10000_out` (`-0.169075164` / `-0.169016441`) | **2 / 2 EXACT MATCH** |
| `binarytrees` | `6_out` (`stretch 7 -> 255`), `10_out` (`stretch 11 -> 4095`, exact `\t` tabs) | **2 / 2 EXACT MATCH** |
| `mandelbrot` | `1_out` (`345a5154...`), `200_out` (`b824dffc...`), `500_out` (`15c00e9a...`) | **3 / 3 EXACT MATCH** |

## Live Measured Highlights (Apple M4 Max)

See [`BENCHMARK.md`](BENCHMARK.md) for the complete apples-to-apples report against Go 1.27 on the exact same machine.

- **`binarytrees(18)`**: **Taut (`kova -O3`) = `475.2 ms`** min — **2.85x faster than Go 1.27 (`1,352.5 ms`)** and **1.48x faster than Taut LLVM `-O3` (`701.3 ms`)**, with **0 GC pauses** (`live=0`) and a **72.2 KB** binary (**33.7x smaller than Go's 2.43 MB**).
- **`spectral-norm(4000)`**: **Taut (`kova -O3`) = `458.5 ms`** min — beats both **Taut LLVM `-O3` (`486.0 ms`)** and **Go 1.27 (`560.5 ms` min / `634.4 ms` med)** by **1.22x–1.38x**.
- **`mandelbrot(5000)`**: **Taut (`llvm -O3`) = `1.36 s`** / **Taut (`kova -O3`) = `1.44 s`** (`1.52 s` med, beating LLVM median `1.84 s`) — **1.77x–1.87x faster than Go 1.27 (`2.55 s`)** while preserving strict IEEE-754 MD5 parity (`200_out`/`500_out` exact, whereas Go ARM64 FMA contraction drifts from upstream `200_out`/`500_out`).
- **`nbody(5000000)`**: **Taut (`llvm -O3`) = `611.7 ms`** / **Taut (`kova -O3`) = `684.7 ms`**, bit-exact `-0.169083134`, `71.2 KB` binary (**35.9x smaller than Go's 2.55 MB**).

## Local Verification & Build

```bash
taut fmt --check entries/pl-benchmarks
lint_style --strict --deny-warnings --max-file-loc 1450 entries/pl-benchmarks
taut test --backend kova entries/pl-benchmarks/spectral-norm/spectral_norm_test.taut
taut test --backend kova entries/pl-benchmarks/nbody/nbody_test.taut
taut test --backend kova entries/pl-benchmarks/binarytrees/binarytrees_test.taut
taut test --backend kova entries/pl-benchmarks/mandelbrot/mandelbrot_test.taut
docker build -t taut-pl-benchmarks entries/pl-benchmarks
```

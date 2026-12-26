# `zupat/related_post_gen` — Pure-Taut Single-Core Entry

Upstream-ready, formally verified Pure-Taut single-core entry for [`zupat/related_post_gen`](https://github.com/zupat/related_post_gen) (`taut/`).

## Rules Compliance Checklist (`zupat/related_post_gen` + `D-84`)

- **Zero FFI / inline assembly**: 100% Pure Taut using `std.collections.Map`, `std.encoding.json`, `std.encoding.serde`, `std.os.fs`, `std.time`.
- **Zero `unsafe{}` blocks**: `0 unsafe{}` across the entire file.
- **Zero disabled runtime checks**: All 726 bounds checks and 1,997 overflow-free operations are mathematically proven at compile time via Taut's L0/L1-Z3 verifier (**3,311 proofs verified**).
- **Zero SIMD intrinsics in user code**, **zero hardcoded post counts**, **zero computation caching**.
- **General**: Supports arbitrary UTF-8 string tags, arbitrary tag counts (`100+` tags supported, no 8-bit tag-ID cap), and up to `1,000,000` posts (`135 MiB` peak RSS at 60k posts, well under the 8 GB ceiling).
- **Runtime JSON**: Parses `../posts.json` at runtime via zero-AST streaming `std.encoding.json.from_json_string` (`@derive(Serialize, Deserialize)`) and writes `../related_posts_taut.json`.

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified)
- **Kova**: `v1.4.0` (SHA-256 verified)

## Verification & Measured Local Performance (Apple M4 Max)

See [`BENCHMARK.md`](BENCHMARK.md) for the complete apples-to-apples report against Rust, C++, Go, and Python on the same machine.

- **Exact Parity**: `verify.py` **PASS** on `5k` (official `posts.json`), `20k`, and `60k` datasets; Kova `-O3` and LLVM `-O3` produce **bit-for-bit identical JSON**.
- **Taut (`kova -O3`)**: **36.60 ms** (min `32.44 ms`) on 5k / **452.87 ms** on 20k / **4.04 s** on 60k — **1.58x–4.54x faster than LLVM `-O3`**, **16.2x faster than Python**, **111.4 KiB** native binary (#1 smallest vs C++ 200 KiB, Rust 376 KiB, Go 3.66 MiB), and **135.2 MiB** peak RSS at 60k (**4.34x less RAM than C++**, **1.40x less RAM than Go**).
- **Formatting & Style**: `taut fmt --check` PASS, `taut check` PASS (**3,311 proofs**), `lint_style --strict --deny-warnings` PASS (**0 violations**).

## Upstream `run.sh` Integration Snippet

```bash
run_taut() {
    echo "Running Taut" &&
        cd ./taut &&
        if [ -z "$appendToFile" ]; then # only build on 5k run
            taut build --backend kova --opt O3 main.taut -o related
        fi &&
        run_command "Taut" $runs ./related &&
        check_output "related_posts_taut.json"
}
```

## Local Build & Run

```bash
taut fmt --check entries/related-post-gen/main.taut
taut check entries/related-post-gen/main.taut
taut build --backend kova --opt O3 entries/related-post-gen/main.taut -o /tmp/related_taut
RELATED_POSTS_IN=/path/to/posts.json RELATED_POSTS_OUT=/tmp/related_posts_taut.json /tmp/related_taut
```

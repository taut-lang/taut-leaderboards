# `the-benchmarker/web-frameworks` — Pure-Taut (`taut/std-http`) Submission

Upstream-ready Pure-Taut HTTP/1.1 entry implementing the full **V2 6-route benchmark contract** for [`the-benchmarker/web-frameworks`](https://github.com/the-benchmarker/web-frameworks) under `D-84` Zero-Benchmark-Hack rules (`0 unsafe{}`, zero response caching, zero compression, zero access/error logging, RFC 9110 `Date` header on every 200 response).

## Pinned Toolchain

- **Taut**: `v0.8.0` (SHA-256 verified for `x86_64-unknown-linux-gnu` and `aarch64-unknown-linux-gnu`)
- **Kova**: `v1.4.0` (SHA-256 verified for `x86_64-unknown-linux-gnu` and `aarch64-unknown-linux-gnu`)
- **HTTP Engine**: `std.net.http.http_serve_sharded_wire_handler` (verified multi-core sharded epoll/kqueue wire server, `SO_REUSEPORT`, strict RFC 9112 smuggling & chunked transfer-encoding compliance)
- **JSON & Crypto**: `std.encoding.json`, `std.crypto` (pure-Taut FIPS 180-4 SHA-256), `std.time`

## Implemented V2 Contract Routes (Port `3000`)

| Route | Contract Behavior |
|---|---|
| `GET /` | `200 OK`, empty body, RFC 9110 `Date` header |
| `POST /user` | `200 OK`, empty body, RFC 9110 `Date` header |
| `GET /user/{id}` | Percent-decodes `{id}`, requires exactly 8 ASCII digits (`0`–`9`), ignores query params; returns `{"id":"..."}` (`400`/`404` otherwise) |
| `GET /serialization?seed=...` | Requires single query param `seed` with exactly 8 lowercase ASCII letters (`a`–`z`), rejects duplicate/extra/percent-encoded duplicate keys; returns 100 `{"seed":"..."}` JSON objects |
| `POST /deserialization` | Validates JSON media types (`application/json`, `*+json`, `text/x-json`, `application/jsonrequest`) before body/query (`415`), rejects query params (`400`), parses 100 items with integral `id` in `[0, 1000000]` (including `2.0` / `2e0`) via `std.encoding.json`, returns `{"count":100,"checksum":...}` |
| `POST /upload` | Validates `multipart/form-data` media type before parsing (`415`), enforces RFC 2046 §5.1.1 & RFC 9110 boundary rules (`400`), parses RFC 7578 parts (Content-Length & chunked), requires exactly one selected `file` upload (ignoring `filename=""`, rejecting text `file` fields & duplicates), hashes raw file bytes via `std.crypto.crypto_sha256_bytes`, returns `{"first_byte":...,"last_byte":...,"checksum":"..."}` |

## Local Verification & Conformance Evidence

- **Formal Verification (`taut check`)**: **PASS** — **4,543 proofs verified** (`3,985` L0-fast + `558` L1-Z3), **1,098 bounds checks eliminated**, **3,060 overflow-free ops**, `0 unsafe{}`.
- **Formatting & Style Gate**: `taut fmt --check` PASS, `lint_style --strict --deny-warnings` PASS (**0 violations**).
- **Native Binary Footprint (macOS arm64)**: **205 KB** (`--backend kova --opt O3`), **244 KB** (`--backend llvm --opt O3`).
- **Full V2 HTTP Conformance Suite**: **246 / 246 PASS** on both Kova `-O3` and LLVM `-O3` builds (covering all 6 routes, Content-Length & multi-chunk `Transfer-Encoding: chunked`, RFC 9110 IMF-fixdate `Date` header validation, zero `Content-Encoding` even under `Accept-Encoding: gzip, deflate, br`, `400`/`404`/`415` precedence, 256 KiB load upload, and RFC 2046 invalid boundary rejection).
- **Docker Container Verification**: Built cleanly with `docker build` using SHA-256-pinned `taut v0.8.0` + `kova v1.4.0` (`8.5 s` compile+verify+link inside container, `110.6 MiB` `debian:13-slim` runtime image); all 6 V2 routes verified live against container port `3000`.

## Upstream PR File Mapping (`the-benchmarker/web-frameworks`)

When opening the upstream PR against `the-benchmarker/web-frameworks` (`develop` branch), place these files at:

- `taut/config.yaml` — `language:` + default `framework:` section from [`config.yaml`](config.yaml)
- `taut/Dockerfile` — parameterized version of [`Dockerfile`](Dockerfile) using upstream `{{#files}}` / `{{{command}}}` Mustache placeholders
- `taut/std-http/config.yaml` — `framework:` metadata (`github: taut-lang/taut`, `version: '0.8'`, default V2 specs)
- `taut/std-http/taut.toml` — [`taut.toml`](taut.toml)
- `taut/std-http/main.taut` — [`main.taut`](main.taut)

## Local Build & Test

```bash
taut fmt --check entries/web-frameworks/main.taut
taut check entries/web-frameworks/main.taut
taut build entries/web-frameworks/main.taut --backend kova --opt O3 -o /tmp/taut-wf-server
docker build -t taut-std-http entries/web-frameworks
docker run --rm -p 3000:3000 taut-std-http
```

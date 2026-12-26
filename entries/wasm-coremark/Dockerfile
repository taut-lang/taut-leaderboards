# Portable reproducible runner for wasm3/wasm-coremark using SHA-256-pinned taut-lang/wasmvm v0.1.0
# (Official v0.1.0 multi-platform release built with pinned taut v0.8.0 + kova v1.4.0)
FROM debian:13-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl ca-certificates && rm -rf /var/lib/apt/lists/*

ARG TARGETARCH
ARG WASMVM_VERSION=v0.1.0
ARG COREMARK_WASM_SHA256=5acb1c0e9c73b468072b575859462d10b0b6686107d9996edf53567d2978846c

RUN set -eux; \
    if [ "$TARGETARCH" = "arm64" ]; then \
      ARCH_TRIPLE="aarch64-unknown-linux-gnu"; \
      WASMVM_SHA="60f699152e10cf44ca92bf7f0d0cdfdfbe1a09fafd2ae05b6da4e45f07ac4caa"; \
    else \
      ARCH_TRIPLE="x86_64-unknown-linux-gnu"; \
      WASMVM_SHA="dba2b2307984645ca6246134057749207bc1a5d2e2b26597f7784003f736ca12"; \
    fi; \
    curl -fsSL "https://github.com/taut-lang/wasmvm/releases/download/${WASMVM_VERSION}/wasmvm-${WASMVM_VERSION}-${ARCH_TRIPLE}.tar.gz" -o /tmp/wasmvm.tar.gz; \
    echo "${WASMVM_SHA}  /tmp/wasmvm.tar.gz" | sha256sum -c -; \
    mkdir -p /opt/wasmvm /bench; \
    tar -xzf /tmp/wasmvm.tar.gz -C /opt/wasmvm; \
    rm -f /tmp/wasmvm.tar.gz; \
    curl -fsSL https://wasm3.github.io/wasm-coremark/coremark.wasm -o /bench/coremark.wasm; \
    echo "${COREMARK_WASM_SHA256}  /bench/coremark.wasm" | sha256sum -c -

ENV PATH="/opt/wasmvm/bin:${PATH}"
ENV TAUT_WASMVM_LIBKOVA=/opt/wasmvm/lib/libkova.so
WORKDIR /bench
ENTRYPOINT ["/opt/wasmvm/bin/wasmvm"]
CMD ["run", "--wasi", "--backend", "native", "--tier", "2", "/bench/coremark.wasm"]

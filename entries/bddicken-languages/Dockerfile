# Reproducible Linux container for bddicken/languages Pure-Taut entries
# Pinned SHA-256 Taut v0.8.0 + Kova v1.4.0 toolchains (Zero Python).
FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl clang lld libc6-dev z3 bash gawk && \
    rm -rf /var/lib/apt/lists/*

ARG TARGETARCH
ARG TAUT_VERSION=v0.8.0
ARG KOVA_VERSION=v1.4.0

RUN set -eux; \
    if [ "$TARGETARCH" = "arm64" ]; then \
      ARCH_TRIPLE="aarch64-unknown-linux-gnu"; \
      TAUT_SHA="5b999fb35ef88a92de4d36dc69775364ab0c68e14f08ba4737d94bb8f2b4d8ff"; \
      KOVA_SHA="811f77d4ff93650aba308f795c8f4e0f56fc3c3b5c4f4ba4b57df7baf1a240d4"; \
    else \
      ARCH_TRIPLE="x86_64-unknown-linux-gnu"; \
      TAUT_SHA="4deaad4f4ade338a5d77393b6798e339063cd21964bdc97d926d6cc718da051b"; \
      KOVA_SHA="b0a845569ebf79c396e69ed32a9b46dbdf3759a6557d23849e8f304b1ec22b47"; \
    fi; \
    curl -fsSL "https://github.com/taut-lang/taut/releases/download/${TAUT_VERSION}/taut-${TAUT_VERSION}-${ARCH_TRIPLE}.tar.gz" -o /tmp/taut.tar.gz; \
    echo "${TAUT_SHA}  /tmp/taut.tar.gz" | sha256sum -c -; \
    mkdir -p /opt/taut /opt/kova; \
    tar -xzf /tmp/taut.tar.gz --strip-components=1 -C /opt/taut; \
    rm -f /tmp/taut.tar.gz; \
    curl -fsSL "https://github.com/taut-lang/kova/releases/download/${KOVA_VERSION}/kova-${KOVA_VERSION}-${ARCH_TRIPLE}.tar.gz" -o /tmp/kova.tar.gz; \
    echo "${KOVA_SHA}  /tmp/kova.tar.gz" | sha256sum -c -; \
    tar -xzf /tmp/kova.tar.gz --strip-components=1 -C /opt/kova; \
    rm -f /tmp/kova.tar.gz

ENV PATH="/opt/taut/bin:/opt/kova/bin:$PATH"
ENV TAUT_STD_DIR=/opt/taut/share/taut/std
ENV KOVA_BIN=/opt/kova/bin/kova

WORKDIR /bench
COPY . /bench/

RUN mkdir -p /bench/out && \
    taut build --backend kova --opt O3 /bench/loops/run.taut -o /bench/out/loops && \
    taut build --backend kova --opt O3 /bench/fibonacci/run.taut -o /bench/out/fibonacci && \
    taut build --backend kova --opt O3 /bench/levenshtein/run.taut -o /bench/out/levenshtein && \
    taut build --backend kova --opt O3 /bench/hello-world/run.taut -o /bench/out/hello-world

CMD ["bash", "-lc", "/bench/out/hello-world && /bench/out/loops 1 0 40 && /bench/out/fibonacci 1 0 37"]

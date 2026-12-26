# Reproducible Wave-4 container for Carve (C++23 + --verify-c) benchmarks vs Clang
FROM ubuntu:24.04

ARG TAUT_VERSION=v0.8.0
ARG KOVA_VERSION=v1.4.0
ARG CARVE_REF=8553779

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates curl git clang libc++-dev libc++abi-dev z3 \
    && rm -rf /var/lib/apt/lists/*

# Install pinned Taut v0.8.0 + Kova v1.4.0 (update SHA-256 on version bump)
RUN mkdir -p /opt/taut /opt/kova && \
    curl -fsSL "https://github.com/taut-lang/taut/releases/download/${TAUT_VERSION}/taut-${TAUT_VERSION}-x86_64-unknown-linux-gnu.tar.gz" -o /tmp/taut.tar.gz && \
    echo "4deaad4f4ade338a5d77393b6798e339063cd21964bdc97d926d6cc718da051b  /tmp/taut.tar.gz" | sha256sum -c - && \
    tar -xzf /tmp/taut.tar.gz --strip-components=1 -C /opt/taut && rm -f /tmp/taut.tar.gz && \
    curl -fsSL "https://github.com/taut-lang/kova/releases/download/${KOVA_VERSION}/kova-${KOVA_VERSION}-x86_64-unknown-linux-gnu.tar.gz" -o /tmp/kova.tar.gz && \
    echo "b0a845569ebf79c396e69ed32a9b46dbdf3759a6557d23849e8f304b1ec22b47  /tmp/kova.tar.gz" | sha256sum -c - && \
    tar -xzf /tmp/kova.tar.gz --strip-components=1 -C /opt/kova && rm -f /tmp/kova.tar.gz

ENV PATH="/opt/taut/bin:/opt/kova/bin:${PATH}"
ENV TAUT_STD_DIR="/opt/taut/share/taut/std"
ENV KOVA_BIN="/opt/kova/bin/kova"

WORKDIR /bench
COPY . /bench/

# Build carve from pinned ref once multi-platform release is published or source clone is mounted
CMD ["sh", "-c", "echo 'Carve Wave-4 benchmark pack ready (pinned Taut v0.8.0, Kova v1.4.0, Carve ref 8553779)' && ls -la /bench"]

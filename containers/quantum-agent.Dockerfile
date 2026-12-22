# syntax=docker/dockerfile:1
# Local development image for the Rust runtime migration.
FROM rust:1.100-bookworm AS builder

WORKDIR /app
COPY runtime/quantum-agent/ runtime/quantum-agent/
ENV CARGO_BUILD_JOBS=2

# The public Quantum crate versions and checksums are pinned in Cargo.lock.
RUN --mount=type=cache,target=/usr/local/cargo/registry,id=quantum-agent-cargo-registry \
    --mount=type=cache,target=/usr/local/cargo/git,id=quantum-agent-cargo-git \
    --mount=type=cache,target=/app/runtime/quantum-agent/target,id=quantum-agent-release-target \
    cargo build --locked --release \
      --manifest-path runtime/quantum-agent/Cargo.toml \
      --bin server --bin time_window_resume \
    && install -Dm755 runtime/quantum-agent/target/release/server /out/tecton-quantum-server \
    && install -Dm755 runtime/quantum-agent/target/release/time_window_resume /out/tecton-time-window-resume

FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*
RUN groupadd --gid 10001 tecton \
    && useradd --uid 10001 --gid tecton --home-dir /workspace --no-create-home --shell /usr/sbin/nologin tecton \
    && mkdir -p /workspace \
    && chown tecton:tecton /workspace
COPY --from=builder /out/tecton-quantum-server /usr/local/bin/tecton-quantum-server
COPY --from=builder /out/tecton-time-window-resume /usr/local/bin/tecton-time-window-resume
COPY packages/tecton/tecton/skills/ /app/skills/

ENV PORT=2024
ENV TECTON_SKILLS_ROOT=/app/skills
ENV HOME=/workspace
# Mount the model key readable by UID 10001 and keep /workspace writable.
USER tecton
EXPOSE 2024
HEALTHCHECK --interval=5s --timeout=3s --retries=12 \
    CMD ["tecton-quantum-server", "healthcheck"]
ENTRYPOINT ["tecton-quantum-server"]
CMD ["--host", "0.0.0.0", "--port", "2024"]

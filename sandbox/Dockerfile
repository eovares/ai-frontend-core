# Rootless, non-privileged AI execution sandbox for Developer & Validator agents
FROM node:22-bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    python3 \
    python3-pip \
    ca-certificates \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Run as non-root user (existing 'node' user in node:22-bookworm-slim)
USER node
WORKDIR /workspace

# Default: verify containment when container starts
CMD ["bash", "-c", "bash .agents/scripts/verify-sandbox.sh || true; exec bash"]

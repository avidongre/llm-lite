# LiteLLM Local Development Setup

This repository provides a lightweight, containerised environment for running **LiteLLM** with a set of pre‑configured models (Bedrock, NVIDIA NIM, etc.). The quick‑win changes have been applied to improve reproducibility, security, and observability.

## Quick Start

```bash
# 1. Build and start the container
docker compose up -d

# 2. Verify the service is healthy
docker compose ps   # should show "healthy" status
```

The API will be exposed on `http://localhost:4000/v1`.

## Running the Test Suite

```bash
# Inside the container (or using the local python env)
python -m pip install -r requirements.txt
python test_litellm.py   # basic model call test
python test_debug.py      # debug example (reads API key from env)
```

## Configuration

- **Model list** – defined in `lite_llm_config.yaml`. Add or remove models there.
- **Secrets** – API keys are read from environment variables.  
  - `NVIDIA_NIM_API_KEY` – required for NVIDIA models.  
  - AWS credentials are automatically used from the mounted `~/.aws` directory.

## Security & Best Practices

- **Pinned dependencies** – `requirements.txt` now pins exact versions.
- **Docker ignore** – `.dockerignore` excludes caches, virtual environments, and local test files from the image.
- **Healthcheck** – Docker‑Compose includes a healthcheck that curls `/health`.
- **No hard‑coded secrets** – `test_debug.py` now reads the NVIDIA key from the environment.

## Customising the Port

If port `4000` conflicts on your host, set the environment variable `LITELLM_PORT` before starting:

```bash
export LITELLM_PORT=5000
docker compose up -d
```

The container will map `${LITELLM_PORT}:4000` automatically.

## Cleanup

```bash
docker compose down
docker image prune -f   # remove the built image if desired
```

---

*This README was added as part of the quick‑win improvements.*
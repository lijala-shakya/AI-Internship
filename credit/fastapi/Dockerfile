# Use a lightweight Debian-slim Python image with uv pre-installed (adds glibc support)
FROM --platform=linux/amd64 ghcr.io/astral-sh/uv:python3.11-bookworm-slim

# Set working directory inside the container
WORKDIR /app

# Enable bytecode compilation for faster startups
ENV UV_COMPILE_BYTECODE=1

# Copy dependency files first (Leverages Docker layer caching)
COPY pyproject.toml ./

# Install dependencies without installing the project itself yet
RUN uv sync --no-install-project --no-dev

# Copy the application code and model artifacts
COPY main.py ./
COPY api/ ./api/
COPY model/ ./model/

# Expose FastAPI's default port
EXPOSE 8000

# Run the FastAPI application using uv
CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
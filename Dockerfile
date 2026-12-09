FROM python:3.13-slim

LABEL org.opencontainers.image.title="penguins-etl" \
      org.opencontainers.image.description="ETL pipeline: average Palmer Penguins body mass (kg) by species and island" \
      org.opencontainers.image.source="https://github.com/LeoParkk/data-project-1-lp"

COPY --from=ghcr.io/astral-sh/uv:0.12.18 /uv /bin/uv
RUN useradd --create-home app
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache
COPY src/ ./src/
COPY tests/ ./tests/
COPY data/ ./data/ 
COPY expected/ ./expected/

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH=/app/src

USER app
CMD ["python", "-m", "penguins_etl.pipeline", "data/penguins_sample.csv", "output/summary.csv"]

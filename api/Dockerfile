FROM python:3.14-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/opt/venv

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project --no-dev --no-editable

COPY wrdz/ ./wrdz/
RUN uv sync --locked --no-dev --no-editable


FROM python:3.14-slim

RUN useradd --create-home --uid 1000 wrdz

COPY --from=builder --chown=wrdz:wrdz /opt/venv /opt/venv
COPY --from=builder --chown=wrdz:wrdz /app/wrdz /app/wrdz

RUN mkdir /data
RUN chown -R wrdz:wrdz /data

WORKDIR /app
USER wrdz

ENV PATH="/opt/venv/bin:$PATH"

EXPOSE 8000
ENTRYPOINT ["api"]

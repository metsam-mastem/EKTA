FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /workspace
COPY requirements.txt /tmp/requirements.txt
RUN python -m pip install --no-cache-dir --requirement /tmp/requirements.txt \
    && groupadd --gid 10001 compute \
    && useradd --uid 10001 --gid 10001 --no-create-home --shell /usr/sbin/nologin compute \
    && mkdir -p /workspace/input /workspace/output \
    && chown -R 10001:10001 /workspace
USER 10001:10001
WORKDIR /workspace/output

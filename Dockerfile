FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY tapo_webpanel/ ./
RUN pip install --no-cache-dir -e .

EXPOSE 80

ENV HTTP_IP=0.0.0.0 \
    HTTP_PORT=80 \
    TAPO=""

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]

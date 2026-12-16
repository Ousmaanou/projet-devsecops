FROM python:3.11-slim AS builder
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir --target=/install -r requirements.txt

FROM gcr.io/distroless/python3-debian12:nonroot
WORKDIR /app
COPY --from=builder /install /install
COPY app/app.py .

ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION
ENV PYTHONPATH=/install

EXPOSE 8080

ENTRYPOINT ["/usr/bin/python3", "-m", "gunicorn", "--bind", "0.0.0.0:8080", "app:app"]

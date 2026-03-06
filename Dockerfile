FROM python:3.12-slim

COPY . /package
WORKDIR /package

RUN pip install --no-cache-dir uv && uv sync --frozen

ENTRYPOINT ["uv", "run", "parnet"]

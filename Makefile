.DEFAULT_GOAL := help
.PHONY: help env env_lock test


help:
	@echo "make env       # create/update .venv with uv"
	@echo "make env_lock  # regenerate uv.lock"
	@echo "make test      # run tests in uv environment"

env:
	uv sync

env_lock:
	uv lock

test:
	uv run -m pytest -q

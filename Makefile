PY ?= python3
VENV ?= .venv
ifeq ($(OS),Windows_NT)
  BIN = $(VENV)/Scripts
else
  BIN = $(VENV)/bin
endif
P = $(BIN)/python

.PHONY: install install-ecosystem lint validate check manifest test ecosystem run demo clean

install:
	$(PY) -m venv $(VENV)
	$(P) -m pip install -q --upgrade pip
	$(P) -m pip install -q -e ".[dev]"

install-ecosystem: install
	$(P) -m pip install -q -e ".[ecosystem]"

lint:
	$(P) -m ruff check tools tests

validate:
	$(P) tools/validate.py

manifest:
	$(P) tools/build_manifest.py

check: lint validate
	$(P) tools/build_manifest.py --check

test: check
	$(P) -m pytest -q

ecosystem:
	$(P) tools/ecosystem_check.py --strict

run:
	cp skills.manifest.json web/skills.manifest.json
	@echo "Serving the catalog at http://localhost:8000"
	cd web && $(abspath $(P)) -m http.server 8000

demo:
	$(P) tools/mcp_server.py --once '{"name": "route_request", "arguments": {"request": "draft an invoice for my client"}}'
	$(P) tools/mcp_server.py --once '{"name": "route_request", "arguments": {"request": "write a terraform module for an s3 bucket"}}'
	$(P) skills/sentinel/meta/self-expanding-healer/scripts/cluster_failures.py skills/sentinel/meta/self-expanding-healer/data/sample-results.json

clean:
	rm -rf .pytest_cache .ruff_cache web/skills.manifest.json _site

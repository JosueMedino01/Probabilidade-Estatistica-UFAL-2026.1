.SHELL := /bin/bash

config:
	python3 -m venv .venv && \
    source .venv/bin/activate && \
    python3 -m pip install pandas

run:
	python3 src/app.py